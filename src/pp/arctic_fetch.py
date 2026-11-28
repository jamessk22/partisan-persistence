import argparse
import hashlib
import json
import logging
import os
import sys
import time
from collections import Counter
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

import pyarrow as pa
import requests

from pp.arctic_clean import (COMMENT_SCHEMA, POST_SCHEMA, clean_comment, clean_post, iter_jsonl,
                             verify_archive, verify_parquet, write_archive, write_parquet)
from pp.arctic_common import SUBREDDITS, Report, Subreddit
from pp.hashing import author_key

BASE_URL = "https://arctic-shift.photon-reddit.com/api"
USER_AGENT = "partisan-persistence/0.1 (research; https://github.com/jamessk22)"
REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_ROOT = REPO_ROOT / "data"
REQUEST_DELAY = 1.0  # D3
REQUEST_TIMEOUT = 120
STEP_DOWN_LIMIT = 100
ARCHIVE_CUTOFF_BYTES = 1_500_000_000  # log B, 2c
HASH_SCHEME = "HMAC-SHA256/16hex, key=author_key(AUTHOR_HASH_SALT)"
LOG = logging.getLogger("pp.arctic_fetch")

KINDS = ("comments", "posts")
MONTHS = ("2016-09", "2016-10", "2016-11", "2016-12")
STAGES = ("fetching", "fetched", "done")
REPORT_FILES = ("MANIFEST.md", "daily_counts.csv", "daily_counts.png")


def utc_iso(ts: int) -> str:
    return datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def now_iso() -> str:
    return utc_iso(int(time.time()))


@dataclass(frozen=True)
class Chunk:
    key: str
    kind: str
    sub: Subreddit
    start: int
    end: int
    month: str | None


def _epoch(year: int, month: int, day: int = 1) -> int:
    return int(datetime(year, month, day, tzinfo=timezone.utc).timestamp())


def _month_chunk(sub: Subreddit, kind: str, month: str) -> Chunk:
    year, m = map(int, month.split("-"))
    end = _epoch(year + 1, 1) if m == 12 else _epoch(year, m + 1)
    return Chunk(f"{sub.name}/{kind}-{month}", kind, sub, _epoch(year, m), end, month)


def _build_chunks() -> dict[str, Chunk]:
    chunks = {}
    for sub in SUBREDDITS.values():
        for kind in KINDS:
            for month in MONTHS:
                chunk = _month_chunk(sub, kind, month)
                chunks[chunk.key] = chunk
        match_test = Chunk(f"{sub.name}/match-test", "comments", sub, _epoch(2016, 10, 1), _epoch(2016, 10, 2), None)
        chunks[match_test.key] = match_test
    return chunks


CHUNKS = _build_chunks()


@dataclass(frozen=True)
class ChunkPaths:
    staging_jsonl: Path
    checkpoint: Path
    log: Path
    parquet_tmp: Path
    archive_tmp: Path
    parquet: Path
    archive: Path
    provenance: Path


def chunk_paths(chunk: Chunk, data_root: Path) -> ChunkPaths:
    sub = chunk.sub.name
    name = chunk.key.split("/", 1)[1]
    staging = data_root / "staging/arctic_shift" / sub
    return ChunkPaths(
        staging_jsonl=staging / f"{name}.jsonl",
        checkpoint=staging / f"{name}.ckpt.json",
        log=staging / f"{name}.log",
        parquet_tmp=staging / f"{name}.parquet.tmp",
        archive_tmp=staging / f"{name}.jsonl.zst.tmp",
        parquet=data_root / "corpus/arctic_shift" / chunk.kind / f"subreddit={sub}" / f"{chunk.month or name}.parquet",
        archive=data_root / "archive/arctic_shift" / sub / f"{name}.jsonl.zst",
        provenance=data_root / "corpus/arctic_shift/provenance" / sub / f"{name}.json",
    )


class StuckSecond(Exception):
    pass


class TooManyFailures(Exception):
    pass


class BadPage(Exception):
    pass


class ServerTimeout(Exception):
    pass


class BadResponse(Exception):
    pass


class RateLimited(Exception):
    def __init__(self, wait: float):
        super().__init__(f"rate limited, reset in {wait:.0f}s")
        self.wait = wait


class Transient(Exception):
    pass


def select_new(page: list[dict], cursor_ts: int, seen: set[str], end: int) -> list[dict]:
    previous = None
    for r in page:
        ts = r["created_utc"]
        if ts < cursor_ts or ts >= end:
            raise BadPage(f"id {r['id']}: created_utc outside [{utc_iso(cursor_ts)}, {utc_iso(end)})")
        if previous is not None and ts < previous:
            raise BadPage(f"id {r['id']}: page is not ascending in created_utc")
        previous = ts
    return [r for r in page if not (r["created_utc"] == cursor_ts and r["id"] in seen)]


def advance(new: list[dict], cursor_ts: int, seen: set[str]) -> tuple[int, set[str]]:
    if not new:
        return cursor_ts, seen
    newest = max(r["created_utc"] for r in new)
    if newest == cursor_ts:
        return cursor_ts, seen | {r["id"] for r in new}
    return newest, {r["id"] for r in new if r["created_utc"] == newest}


def rate_limit_wait(headers, now: float, default: float = 60.0) -> float:
    lowered = {k.lower(): v for k, v in headers.items()}
    if "x-ratelimit-reset" in lowered:
        wait = float(lowered["x-ratelimit-reset"])
    elif "x-ratelimit-reset-at" in lowered:
        wait = float(lowered["x-ratelimit-reset-at"]) / 1000 - now
    else:
        wait = default
    return max(1.0, wait)


def backoff(failures: int, base: float = 2.0, cap: float = 300.0) -> float:
    return min(cap, base ** failures)


def get_page(session, kind: str, subreddit: str, after: int, before: int, limit) -> list[dict]:
    params = {"subreddit": subreddit, "after": after, "before": before, "limit": limit, "sort": "asc"}
    try:
        resp = session.get(f"{BASE_URL}/{kind}/search", params=params, timeout=REQUEST_TIMEOUT)
    except (requests.Timeout, requests.ConnectionError, requests.exceptions.ChunkedEncodingError,
            requests.exceptions.ContentDecodingError) as e:
        raise Transient(type(e).__name__) from None
    try:
        body = resp.json()
    except ValueError:
        body = None
    error = body.get("error") if isinstance(body, dict) else None
    # Classification order is the 2026-11-26 revision's rule 1-4; a timeout body wins at any status.
    if isinstance(error, str) and "Timeout" in error:
        raise ServerTimeout(f"status={resp.status_code}")
    if resp.status_code == 429:
        raise RateLimited(rate_limit_wait(resp.headers, time.time()))
    if resp.status_code >= 500:
        raise Transient(f"status={resp.status_code}")
    if resp.status_code == 200 and isinstance(body, dict) and isinstance(body.get("data"), list):
        return body["data"]
    short_error = None if error is None else str(error)[:100]
    raise BadResponse(f"status={resp.status_code} length={len(resp.content)} error={short_error!r}")


_step_down_fired = False


def stepped_down() -> bool:
    return _step_down_fired


def get_page_with_retries(session, kind: str, subreddit: str, after: int, before: int, limit,
                          sleep=time.sleep, max_failures: int = 8, log: logging.Logger = LOG) -> list[dict]:
    global _step_down_fired
    failures = 0
    timeouts_in_a_row = 0
    while True:
        effective_limit = STEP_DOWN_LIMIT if _step_down_fired and limit == "auto" else limit
        try:
            return get_page(session, kind, subreddit, after, before, effective_limit)
        except (ServerTimeout, RateLimited, Transient) as e:
            failures += 1
            timeouts_in_a_row = timeouts_in_a_row + 1 if isinstance(e, ServerTimeout) else 0
            if failures >= max_failures:
                raise TooManyFailures(f"{failures} failures in a row, last {type(e).__name__}: {e}") from e
            if timeouts_in_a_row >= 2 and limit == "auto" and not _step_down_fired:
                _step_down_fired = True
                log.warning("two server timeouts in a row: limit auto -> 100 for the rest of this process")
            wait = e.wait if isinstance(e, RateLimited) else backoff(failures)
            log.warning("%s after=%s failure %d/%d %s (%s): waiting %.0fs",
                        kind, utc_iso(after), failures, max_failures, type(e).__name__, e, wait)
            sleep(wait)


def append_page(fh, records: list[dict]) -> int:
    for r in records:
        fh.write((json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8"))
    fh.flush()
    os.fsync(fh.fileno())
    return os.fstat(fh.fileno()).st_size


@dataclass
class Checkpoint:
    chunk: str
    start: int
    end: int
    cursor_ts: int
    seen: set[str]
    bytes_written: int
    pages: int
    records: int
    stage: str
    stepped_down: bool
    started_utc: str | None
    finished_utc: str | None


def load_checkpoint(path: Path, chunk: Chunk) -> Checkpoint | None:
    if not path.exists():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    cp = Checkpoint(**{**data, "seen": set(data["seen"])})
    if (cp.chunk, cp.start, cp.end) != (chunk.key, chunk.start, chunk.end):
        raise ValueError(f"checkpoint {path.name} belongs to {cp.chunk} [{cp.start}, {cp.end}), not {chunk.key}")
    if cp.stage not in STAGES:
        raise ValueError(f"checkpoint {path.name} has unknown stage {cp.stage!r}")
    return cp


def save_checkpoint(path: Path, cp: Checkpoint) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump({**asdict(cp), "seen": sorted(cp.seen)}, f)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


@dataclass
class Summary:
    chunk: str
    stage: str
    pages: int
    records: int
    bytes_written: int
    stepped_down: bool


def _summary(cp: Checkpoint) -> Summary:
    return Summary(cp.chunk, cp.stage, cp.pages, cp.records, cp.bytes_written, cp.stepped_down)


def _open_staging(path: Path, cp: Checkpoint | None):
    if cp is None:
        return open(path, "wb")
    size = path.stat().st_size if path.exists() else 0
    if size < cp.bytes_written:
        raise RuntimeError(f"{path.name} is {size} bytes, shorter than the checkpoint's {cp.bytes_written}")
    fh = open(path, "ab")
    fh.truncate(cp.bytes_written)
    return fh


def fetch_chunk(chunk: Chunk, paths: ChunkPaths, session, sleep=time.sleep, log: logging.Logger = LOG,
                limit="auto") -> Summary:
    cp = load_checkpoint(paths.checkpoint, chunk)
    if cp is not None and cp.stage != "fetching":
        log.info("%s stage=%s: already fetched, no requests", chunk.key, cp.stage)
        return _summary(cp)
    paths.staging_jsonl.parent.mkdir(parents=True, exist_ok=True)
    fh = _open_staging(paths.staging_jsonl, cp)
    if cp is None:
        cp = Checkpoint(chunk.key, chunk.start, chunk.end, chunk.start, set(), 0, 0, 0, "fetching",
                        False, now_iso(), None)
    log.info("%s stage=fetching from cursor=%s records=%d pages=%d limit=%s",
             chunk.key, utc_iso(cp.cursor_ts), cp.records, cp.pages, limit)
    floor = STEP_DOWN_LIMIT if limit == "auto" else int(limit)
    first_request = True
    with fh:
        while True:
            if not first_request:
                sleep(REQUEST_DELAY)
            first_request = False
            page = get_page_with_retries(session, chunk.kind, chunk.sub.name, cp.cursor_ts - 1, chunk.end, limit,
                                         sleep=sleep, log=log)
            new = select_new(page, cp.cursor_ts, cp.seen, chunk.end)
            if not new:
                if len(page) < floor:
                    break
                raise StuckSecond(f"{len(page)} records at {utc_iso(cp.cursor_ts)} fill a page of {floor}")
            cp.bytes_written = append_page(fh, new)
            cp.cursor_ts, cp.seen = advance(new, cp.cursor_ts, cp.seen)
            cp.pages += 1
            cp.records += len(new)
            cp.stepped_down = cp.stepped_down or stepped_down()
            save_checkpoint(paths.checkpoint, cp)
            log.info("%s stage=fetching page=%d new=%d records=%d cursor=%s",
                     chunk.key, cp.pages, len(new), cp.records, utc_iso(cp.cursor_ts))
    cp.stepped_down = cp.stepped_down or stepped_down()
    cp.stage = "fetched"
    cp.finished_utc = now_iso()
    save_checkpoint(paths.checkpoint, cp)
    log.info("%s stage=fetched pages=%d records=%d bytes=%d stepped_down=%s",
             chunk.key, cp.pages, cp.records, cp.bytes_written, cp.stepped_down)
    return _summary(cp)


def verify_raw(path: Path, cp: Checkpoint) -> Report:
    problems = []
    if path.stat().st_size != cp.bytes_written:
        problems.append("file size does not match checkpoint bytes_written")
    hours = Counter()
    ids = set()
    rows = 0
    lowest = highest = None
    with open(path, "rb") as f:
        for n, line in enumerate(f, 1):
            try:
                r = json.loads(line)
            except ValueError:
                problems.append(f"line {n}: does not parse")
                continue
            rows += 1
            rid = r.get("id") if isinstance(r, dict) else None
            if not isinstance(rid, str):
                problems.append(f"line {n}: field id missing")
                continue
            if rid in ids:
                problems.append(f"line {n}: id {rid}: duplicate id")
            ids.add(rid)
            ts = r.get("created_utc")
            if not isinstance(ts, int) or isinstance(ts, bool):
                problems.append(f"line {n}: id {rid}: field created_utc not an int")
                continue
            if not cp.start <= ts < cp.end:
                problems.append(f"line {n}: id {rid}: field created_utc out of bounds")
            hours[ts - ts % 3600] += 1
            lowest = ts if lowest is None else min(lowest, ts)
            highest = ts if highest is None else max(highest, ts)
    if rows != cp.records:
        problems.append("record count does not match checkpoint records")
    details = {
        "hour_counts": {utc_iso(h): c for h, c in sorted(hours.items())},
        "zero_count_hours": [utc_iso(h) for h in range(cp.start, cp.end, 3600) if h not in hours],
        "min_created_utc": lowest,
        "max_created_utc": highest,
    }
    return Report(ok=not problems, rows=rows, problems=problems, details=details)


def _ids_in_window(path: Path, start: int, end: int) -> set[str]:
    with open(path, "rb") as f:
        return {r["id"] for r in map(json.loads, f) if start <= r["created_utc"] < end}


def compare_ids(a_path: Path, b_path: Path, start: int, end: int) -> tuple[set[str], set[str]]:
    a = _ids_in_window(a_path, start, end)
    b = _ids_in_window(b_path, start, end)
    return a - b, b - a


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


class _UTCFormatter(logging.Formatter):
    converter = time.gmtime


def setup_logging(log_path: Path) -> logging.Logger:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    formatter = _UTCFormatter("%(asctime)s %(levelname)s %(message)s", datefmt="%Y-%m-%dT%H:%M:%SZ")
    for h in list(LOG.handlers):
        h.close()
        LOG.removeHandler(h)
    for handler in (logging.FileHandler(log_path, encoding="utf-8"), logging.StreamHandler(sys.stderr)):
        handler.setFormatter(formatter)
        LOG.addHandler(handler)
    LOG.setLevel(logging.INFO)
    return LOG


def make_session() -> requests.Session:
    session = requests.Session()
    session.headers["User-Agent"] = USER_AGENT
    return session


def cmd_fetch(args) -> int:
    chunk = CHUNKS[args.chunk]
    paths = chunk_paths(chunk, Path(args.out) if args.out else DATA_ROOT)
    log = setup_logging(paths.log)
    limit = "auto" if args.limit == "auto" else int(args.limit)
    try:
        # time.sleep is looked up here, not bound as a default, so tests can replace it.
        fetch_chunk(chunk, paths, make_session(), sleep=time.sleep, log=log, limit=limit)
    except Exception:
        log.exception("%s stage=fetching stopped", chunk.key)
        return 1
    return 0


class VerifyFailed(Exception):
    def __init__(self, check: str, report: Report):
        self.check = check
        self.report = report
        super().__init__(f"{check} failed with {len(report.problems)} problems listed: {report.problems[:5]}")


def _staging_tmps(paths: ChunkPaths) -> list[Path]:
    return [paths.parquet_tmp, paths.archive_tmp, _provenance_tmp(paths),
            paths.checkpoint.with_name(paths.checkpoint.name + ".tmp")]


def _provenance_tmp(paths: ChunkPaths) -> Path:
    return paths.staging_jsonl.parent / (paths.provenance.name + ".tmp")


def _delete(paths: list[Path]) -> None:
    for path in paths:
        path.unlink(missing_ok=True)


def _require_ok(check: str, report: Report) -> None:
    if not report.ok:
        raise VerifyFailed(check, report)


def _fsync(path: Path) -> None:
    with open(path, "rb") as f:
        os.fsync(f.fileno())


def _write_json_atomically(tmp: Path, path: Path, data: dict) -> None:
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        f.flush()
        os.fsync(f.fileno())
    path.parent.mkdir(parents=True, exist_ok=True)
    os.replace(tmp, path)


def run(chunk: Chunk, paths: ChunkPaths, session, key: bytes, sleep=time.sleep, log: logging.Logger = LOG,
        level: int = 19, data_page_size: int = 8 * 1024 * 1024, batch_rows: int = 100_000) -> None:
    if chunk.month is None:
        raise ValueError(f"{chunk.key} supports fetch only; run never cleans it")
    cp = load_checkpoint(paths.checkpoint, chunk)
    if cp is not None and cp.stage == "done":
        _delete([paths.staging_jsonl, *_staging_tmps(paths)])
        log.info("%s stage=done: nothing to do, no requests", chunk.key)
        return
    if cp is None or cp.stage == "fetching":
        fetch_chunk(chunk, paths, session, sleep=sleep, log=log)
        cp = load_checkpoint(paths.checkpoint, chunk)

    raw_report = verify_raw(paths.staging_jsonl, cp)
    _require_ok("verify_raw", raw_report)
    raw_sha256 = sha256_file(paths.staging_jsonl)
    log.info("%s stage=fetched verify_raw ok rows=%d zero_count_hours=%d",
             chunk.key, raw_report.rows, len(raw_report.details["zero_count_hours"]))
    # Outputs from before a restart are never trusted: rebuild both from the .jsonl.
    _delete(_staging_tmps(paths))

    write_archive(paths.staging_jsonl, paths.archive_tmp, key, level=level)
    _require_ok("verify_archive", verify_archive(paths.staging_jsonl, paths.archive_tmp, key))
    log.info("%s stage=fetched archive written and verified", chunk.key)

    clean, schema = (clean_comment, COMMENT_SCHEMA) if chunk.kind == "comments" else (clean_post, POST_SCHEMA)
    rows = write_parquet((clean(r, key, chunk.sub) for r in iter_jsonl(paths.staging_jsonl)), paths.parquet_tmp,
                         schema, level=level, data_page_size=data_page_size, batch_rows=batch_rows)
    _require_ok("verify_parquet", verify_parquet(paths.staging_jsonl, paths.parquet_tmp,
                                                 lambda r: clean(r, key, chunk.sub), schema))
    log.info("%s stage=fetched parquet written and verified rows=%d", chunk.key, rows)

    for tmp in (paths.archive_tmp, paths.parquet_tmp):
        _fsync(tmp)
    paths.archive.parent.mkdir(parents=True, exist_ok=True)
    paths.parquet.parent.mkdir(parents=True, exist_ok=True)
    os.replace(paths.archive_tmp, paths.archive)
    os.replace(paths.parquet_tmp, paths.parquet)

    provenance = {
        "chunk": chunk.key,
        "kind": chunk.kind,
        "subreddit": chunk.sub.name,
        "subreddit_id": chunk.sub.id,
        "start": chunk.start,
        "end": chunk.end,
        "start_utc": utc_iso(chunk.start),
        "end_utc": utc_iso(chunk.end),
        "started_utc": cp.started_utc,
        "finished_utc": cp.finished_utc,
        "pages": cp.pages,
        "records": cp.records,
        "raw_sha256": raw_sha256,
        "raw_bytes": cp.bytes_written,
        "archive_sha256": sha256_file(paths.archive),
        "archive_bytes": paths.archive.stat().st_size,
        "parquet_sha256": sha256_file(paths.parquet),
        "parquet_bytes": paths.parquet.stat().st_size,
        "rows": rows,
        "stepped_down": cp.stepped_down,
        "zero_count_hours": raw_report.details["zero_count_hours"],
        "pyarrow_version": pa.__version__,
        "level": level,
        "data_page_size": data_page_size,
        "batch_rows": batch_rows,
        "hash_scheme": HASH_SCHEME,
    }
    _write_json_atomically(_provenance_tmp(paths), paths.provenance, provenance)
    cp.stage = "done"
    save_checkpoint(paths.checkpoint, cp)
    paths.staging_jsonl.unlink()
    log.info("%s stage=done rows=%d archive_bytes=%d parquet_bytes=%d",
             chunk.key, rows, provenance["archive_bytes"], provenance["parquet_bytes"])


def archive_size(data_root: Path) -> dict:
    chunks = {}
    done_by_kind = {kind: [] for kind in KINDS}
    remaining = dict.fromkeys(KINDS, 0)
    for chunk in CHUNKS.values():
        if chunk.month is None:
            continue
        provenance = chunk_paths(chunk, data_root).provenance
        if provenance.exists():
            size = json.loads(provenance.read_text(encoding="utf-8"))["archive_bytes"]
            chunks[chunk.key] = size
            done_by_kind[chunk.kind].append(size)
        else:
            remaining[chunk.kind] += 1
    total = sum(chunks.values())
    # A kind with months left but none done has no mean to project from.
    if any(remaining[kind] and not done_by_kind[kind] for kind in KINDS):
        projected = None
    else:
        projected = total + round(sum(
            sum(done) / len(done) * remaining[kind] for kind, done in done_by_kind.items() if remaining[kind]))
    return {
        "chunks": chunks,
        "total_bytes": total,
        "remaining": remaining,
        "projected_bytes": projected,
        "cutoff_bytes": ARCHIVE_CUTOFF_BYTES,
        "over_cutoff": (total if projected is None else projected) > ARCHIVE_CUTOFF_BYTES,
    }


def verify_corpus(data_root: Path) -> dict:
    verified, missing, problems = [], [], []
    expected = {data_root / "corpus/arctic_shift" / name for name in REPORT_FILES}
    for chunk in CHUNKS.values():
        if chunk.month is None:
            continue
        paths = chunk_paths(chunk, data_root)
        if not paths.provenance.exists():
            missing.append(chunk.key)
            continue
        recorded = json.loads(paths.provenance.read_text(encoding="utf-8"))
        expected |= {paths.provenance, paths.parquet, paths.archive}
        chunk_ok = True
        for label, path in (("parquet", paths.parquet), ("archive", paths.archive)):
            if not path.exists():
                problems.append(f"{chunk.key}: {label} file missing")
                chunk_ok = False
            elif (path.stat().st_size != recorded[f"{label}_bytes"]
                  or sha256_file(path) != recorded[f"{label}_sha256"]):
                problems.append(f"{chunk.key}: {label} does not match its provenance (sha256 or size)")
                chunk_ok = False
        if chunk_ok:
            verified.append(chunk.key)
    # Dot- and underscore-prefixed names are skipped by pd.read_parquet, so only other strays matter.
    unexpected = sorted(
        str(p.relative_to(data_root))
        for top in ("corpus/arctic_shift", "archive/arctic_shift")
        for p in (data_root / top).rglob("*")
        if p.is_file() and p not in expected and not p.name.startswith((".", "_"))
    )
    return {"ok": not problems and not unexpected, "verified": verified, "missing": missing,
            "problems": problems, "unexpected_files": unexpected}


def load_key() -> bytes:
    from pp import config
    return author_key(config.AUTHOR_HASH_SALT)


def cmd_run(args) -> int:
    chunk = CHUNKS[args.chunk]
    paths = chunk_paths(chunk, DATA_ROOT)
    log = setup_logging(paths.log)
    try:
        run(chunk, paths, make_session(), load_key(), sleep=time.sleep, log=log)
    except Exception:
        log.exception("%s stopped", chunk.key)
        return 1
    return 0


def cmd_archive_size(args) -> int:
    result = archive_size(DATA_ROOT)
    print(json.dumps(result, indent=2))
    if result["over_cutoff"]:
        print("Archive projection is over the 1.5 GB cutoff: stop before Night 2 and ask James.", file=sys.stderr)
    return 0


def cmd_verify_corpus(args) -> int:
    result = verify_corpus(Path(args.data_root) if args.data_root else DATA_ROOT)
    print(json.dumps(result, indent=2))
    return 0 if result["ok"] else 1


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="python -m pp.arctic_fetch",
                                     description="Fetch and build the Arctic Shift corpus.",
                                     epilog="chunks: " + ", ".join(CHUNKS))
    commands = parser.add_subparsers(dest="command", required=True)
    fetch = commands.add_parser("fetch", help="fetch one chunk's raw .jsonl (resumable)")
    fetch.add_argument("chunk", choices=list(CHUNKS))
    fetch.add_argument("--out", help="data root to write under instead of data/")
    fetch.add_argument("--limit", choices=["auto", "100"], default="auto")
    fetch.set_defaults(handler=cmd_fetch)
    run = commands.add_parser("run", help="fetch, verify, archive and clean one chunk")
    run.add_argument("chunk", choices=list(CHUNKS))
    run.set_defaults(handler=cmd_run)
    archive_size = commands.add_parser("archive-size", help="archive bytes so far and the projected total")
    archive_size.set_defaults(handler=cmd_archive_size)
    verify = commands.add_parser("verify-corpus", help="re-hash finished files against their provenance")
    verify.add_argument("--data-root", help="data root to check instead of data/ (e.g. a copy on a drive)")
    verify.set_defaults(handler=cmd_verify_corpus)
    return parser


def main(argv: list[str] | None = None) -> int:
    try:
        args = _parser().parse_args(argv)
    except SystemExit as e:
        return e.code if isinstance(e.code, int) else 1
    return args.handler(args)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
