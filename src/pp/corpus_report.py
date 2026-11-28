import argparse
import csv
import json
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

from pp import arctic_fetch as af

CORPUS = Path("corpus/arctic_shift")
FIRST_DAY = date(2016, 9, 1)
DAYS = 122
MONTH_JOINS = (date(2016, 10, 1), date(2016, 11, 1), date(2016, 12, 1))
ELECTION = date(2016, 11, 8)
SAMPLE = 20
BROWSER_FILES = (
    ("r_politics_comments.jsonl", "comments"),
    ("r_politics_comments-sep-oct.jsonl", "comments"),
    ("r_politics_posts.jsonl", "posts"),
)
SUPERSEDED = tuple(name for name, _ in BROWSER_FILES) + ("r_politics_posts.parquet",)
STORAGE_SETTINGS = ("pyarrow_version", "level", "data_page_size", "batch_rows")


def done_chunks(data_root: Path, kind: str) -> list[tuple]:
    found = []
    for chunk in af.CHUNKS.values():
        if chunk.month is None or chunk.kind != kind:
            continue
        paths = af.chunk_paths(chunk, data_root)
        if paths.provenance.exists():
            found.append((chunk, paths, json.loads(paths.provenance.read_text(encoding="utf-8"))))
    return found


def read_ids_and_times(path: Path, filters=None) -> pa.Table:
    table = pq.read_table(path, columns=["id", "created_utc"], filters=filters)
    # Parquet has no seconds unit, so the column reads back as ms; go through seconds to get epoch seconds.
    seconds = table["created_utc"].cast(pa.timestamp("s", tz="UTC")).cast(pa.int64())
    return pa.table({"id": table["id"], "created_utc": seconds})


def duplicates(ids: pa.ChunkedArray) -> tuple[int, list[str]]:
    counts = pc.value_counts(ids)
    repeated = pc.filter(counts.field("values"), pc.greater(counts.field("counts"), 1))
    sample = pc.take(repeated, pc.sort_indices(repeated).slice(0, SAMPLE))
    return len(ids) - len(counts), sample.to_pylist()


def corpus_checks(data_root: Path) -> dict:
    problems, kinds = [], {}
    for kind in af.KINDS:
        ids, rows, outside_total = [], 0, 0
        chunks = done_chunks(data_root, kind)
        for chunk, paths, prov in chunks:
            table = read_ids_and_times(paths.parquet)
            rows += table.num_rows
            if table.num_rows != prov["rows"]:
                problems.append(f"{chunk.key}: parquet has {table.num_rows} rows, provenance says {prov['rows']}")
            ts = table["created_utc"]
            outside = pc.sum(pc.or_(pc.less(ts, chunk.start), pc.greater_equal(ts, chunk.end))).as_py() or 0
            if outside:
                problems.append(f"{chunk.key}: {outside} rows with created_utc outside "
                                f"[{af.utc_iso(chunk.start)}, {af.utc_iso(chunk.end)})")
            outside_total += outside
            ids.extend(table["id"].chunks)
        dupes, sample = duplicates(pa.chunked_array(ids, type=pa.string()))
        if dupes:
            problems.append(f"{kind}: {dupes} duplicate ids across months, e.g. {', '.join(sample)}")
        kinds[kind] = {"files": len(chunks), "rows": rows, "rows_outside_window": outside_total,
                       "duplicate_ids": dupes, "duplicate_id_sample": sample}
    staging_jsonl = sorted(str(p.relative_to(data_root)) for p in (data_root / "staging").rglob("*.jsonl"))
    problems += [f"staging .jsonl left behind: {name}" for name in staging_jsonl]
    return {"kinds": kinds, "staging_jsonl": staging_jsonl, "problems": problems}


def day_list() -> list[date]:
    return [FIRST_DAY + timedelta(days=i) for i in range(DAYS)]


def daily_counts(data_root: Path) -> dict[str, dict[str, int]]:
    first = (FIRST_DAY - date(1970, 1, 1)).days
    counts = {}
    for kind in af.KINDS:
        per_day = [0] * DAYS
        for _, paths, _ in done_chunks(data_root, kind):
            days = pc.divide(read_ids_and_times(paths.parquet)["created_utc"], 86400)
            for row in pc.value_counts(days).to_pylist():
                if 0 <= row["values"] - first < DAYS:
                    per_day[row["values"] - first] += row["counts"]
        counts[kind] = {d.isoformat(): n for d, n in zip(day_list(), per_day)}
    return counts


def write_daily_counts_csv(path: Path, counts: dict) -> None:
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date", *af.KINDS])
        for day in counts[af.KINDS[0]]:
            writer.writerow([day, *(counts[kind][day] for kind in af.KINDS)])


def plot_daily_counts(path: Path, counts: dict) -> None:
    days = day_list()
    fig, axes = plt.subplots(len(af.KINDS), 1, sharex=True, figsize=(12, 7))
    for ax, kind in zip(axes, af.KINDS):
        ax.plot(days, list(counts[kind].values()), linewidth=1.2)
        for join in MONTH_JOINS:
            ax.axvline(join, color="grey", linestyle="--", linewidth=0.8)
        ax.axvline(ELECTION, color="tab:red", linewidth=1, label=f"election ({ELECTION.isoformat()})")
        ax.set_ylabel(kind)
        ax.grid(axis="y", alpha=0.3)
    axes[0].legend(loc="upper left")
    axes[-1].xaxis.set_major_locator(mdates.MonthLocator())
    axes[-1].xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d"))
    fig.suptitle("r/politics comments and posts per UTC day, 2016-09-01 to 2016-12-31")
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)


def daily_summary(counts: dict) -> dict:
    summary = {}
    for kind, per_day in counts.items():
        low = min(per_day, key=per_day.get)
        high = max(per_day, key=per_day.get)
        summary[kind] = {"total": sum(per_day.values()), "lowest_day": {"date": low, "count": per_day[low]},
                         "peak_day": {"date": high, "count": per_day[high]}}
    return summary


def browser_window(path: Path) -> tuple[int, set[str], int, int]:
    rows, ids, lowest, highest = 0, set(), None, None
    with open(path, "rb") as f:
        for line in f:
            r = json.loads(line)
            rows += 1
            ids.add(r["id"])
            ts = r["created_utc"]
            lowest = ts if lowest is None else min(lowest, ts)
            highest = ts if highest is None else max(highest, ts)
    return rows, ids, lowest, highest


def corpus_between(data_root: Path, kind: str, lowest: int, highest: int) -> pa.Table:
    filters = [("created_utc", ">=", datetime.fromtimestamp(lowest, timezone.utc)),
               ("created_utc", "<=", datetime.fromtimestamp(highest, timezone.utc))]
    tables = [read_ids_and_times(paths.parquet, filters) for chunk, paths, _ in done_chunks(data_root, kind)
              if chunk.start <= highest and lowest < chunk.end]
    return pa.table({col: pa.chunked_array([c for t in tables for c in t[col].chunks], type=type_)
                     for col, type_ in (("id", pa.string()), ("created_utc", pa.int64()))})


def browser_times(path: Path, wanted: set[str]) -> dict[str, int]:
    times = {}
    with open(path, "rb") as f:
        for line in f:
            r = json.loads(line)
            if r["id"] in wanted:
                times[r["id"]] = r["created_utc"]
    return times


def unconfirmed_reason(id_: str, t: int, page: list[dict], corpus_at_second: set[str]) -> str | None:
    if id_ in {r["id"] for r in page}:
        return "still served by the API"
    if len(page) >= 100:
        return "page full, cannot confirm"
    api_at_second = {r["id"] for r in page if r["created_utc"] == t}
    if api_at_second != corpus_at_second:
        return (f"API ids at that second differ from the corpus "
                f"(API {len(api_at_second)}, corpus {len(corpus_at_second)})")
    return None


def check_missing(window: pa.Table, kind: str, times: dict[str, int], session, sleep) -> tuple[list, list]:
    removed, unconfirmed = [], []
    for t, id_ in sorted((t, id_) for id_, t in times.items()):
        page = af.get_page_with_retries(session, kind, af.SUBREDDITS["politics"].name, t - 1, t + 1, 100,
                                        sleep=sleep)
        sleep(af.REQUEST_DELAY)
        corpus_at_second = set(pc.filter(window["id"], pc.equal(window["created_utc"], t)).to_pylist())
        reason = unconfirmed_reason(id_, t, page, corpus_at_second)
        if reason:
            unconfirmed.append({"id": id_, "created_utc": af.utc_iso(t), "reason": reason})
        else:
            removed.append({"id": id_, "created_utc": af.utc_iso(t), "records_at_second": len(corpus_at_second)})
    return removed, unconfirmed


def compare_browser_file(data_root: Path, path: Path, kind: str, session, sleep) -> dict:
    rows, ids, lowest, highest = browser_window(path)
    browser = pa.array(sorted(ids), type=pa.string())
    window = corpus_between(data_root, kind, lowest, highest)
    corpus = pc.unique(window["id"])
    missing = pc.filter(browser, pc.invert(pc.is_in(browser, value_set=corpus)))
    extras = len(corpus) - (len(browser) - len(missing))
    removed, unconfirmed = [], []
    if len(missing):
        times = browser_times(path, set(missing.to_pylist()))
        removed, unconfirmed = check_missing(window, kind, times, session, sleep)
    return {
        "file": path.name,
        "kind": kind,
        "rows": rows,
        "distinct_ids": len(browser),
        "window_utc": [af.utc_iso(lowest), af.utc_iso(highest)],
        "corpus_ids_in_window": len(corpus),
        "missing_from_corpus": len(missing),
        "missing_sample": missing.slice(0, SAMPLE).to_pylist(),
        "removed_from_source": removed,
        "unconfirmed": unconfirmed,
        "extras": extras,
        "extras_rate": extras / len(browser),
    }


def browser_comparison(data_root: Path, session, sleep) -> dict:
    raw = data_root / "raw"
    checked = af.now_iso()
    problems, superseded, files = [], [], []
    for name in SUPERSEDED:
        path = raw / name
        if path.exists():
            superseded.append({"file": name, "bytes": path.stat().st_size, "sha256": af.sha256_file(path)})
        else:
            problems.append(f"browser-tool file absent: {name}")
    for name, kind in BROWSER_FILES:
        if not (raw / name).exists():
            continue
        result = compare_browser_file(data_root, raw / name, kind, session, sleep)
        unconfirmed = result["unconfirmed"]
        if unconfirmed:
            items = ", ".join(f"{u['id']} ({u['reason']})" for u in unconfirmed[:SAMPLE])
            problems.append(f"{name}: {len(unconfirmed)} browser-tool ids missing from the corpus and not "
                            f"confirmed removed from the source: {items}")
        files.append(result)
    return {"checked_utc": checked, "files": files, "superseded": superseded, "problems": problems}


def _table(header: list[str], rows: list[list]) -> list[str]:
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    return lines + ["| " + " | ".join(str(v) for v in row) + " |" for row in rows]


def _by_value(provs: list[dict], field: str) -> list[str]:
    groups = {}
    for prov in provs:
        groups.setdefault(prov[field], []).append(prov["chunk"])
    if len(groups) == 1:
        return [f"- `{field}`: `{next(iter(groups))}` (all chunks)"]
    return [f"- `{field}`: `{value}` in {', '.join(chunks)}" for value, chunks in groups.items()]


def _removed_section(comparison: dict) -> list[str]:
    rows = [[f["file"], r["id"], r["created_utc"]] for f in comparison["files"] for r in f["removed_from_source"]]
    if not rows:
        return ["None."]
    return [f"These browser-tool ids are absent from the corpus. On {comparison['checked_utc'][:10]}, each one's "
            "second was queried alone, Arctic Shift no longer returned it, and the ids it returned for that "
            "second were exactly the corpus's; per the `docs/decisions-log.md` 2026-11-28 entry they are not restored.",
            "", *_table(["file", "id", "created_utc"], rows)]


def build_manifest(data_root: Path, checks: dict, summary: dict, comparison: dict, today: str) -> str:
    provs = [prov for kind in af.KINDS for _, _, prov in done_chunks(data_root, kind)]
    size_fields = ("raw_bytes", "parquet_bytes", "archive_bytes")
    totals = {f: sum(p[f] for p in provs) for f in (*size_fields, "rows")}
    lines = [
        "# Arctic Shift corpus manifest",
        "",
        f"Draft written by `python -m pp.corpus_report` on {today}. Reviewed by James: NOT YET.",
        "",
        "All times are UTC. This file holds no usernames, no text, and no field values from any record.",
        "",
        "## Source",
        "",
        f"- Endpoints: `{af.BASE_URL}/comments/search` and `{af.BASE_URL}/posts/search`.",
        "- Parameters: `subreddit`, `after`, `before`, `limit`, `sort=asc`. `limit` is `auto`, dropping to "
        f"{af.STEP_DOWN_LIMIT} for the rest of the process after two server timeouts in a row.",
        f"- User-Agent: `{af.USER_AGENT}`.",
        f"- {af.REQUEST_DELAY:g} s between requests, per process.",
        "- Cursor: each request starts one second before the newest second already fetched, and records "
        "already seen at that second are dropped by `id` (see `docs/plans/r1-arctic-fetch.md`).",
        "",
        "## Scope",
        "",
        "- Subreddit: `politics`.",
        *_by_value(provs, "subreddit_id"),
        f"- Months: {', '.join(af.MONTHS)}. Kinds: {', '.join(af.KINDS)}.",
        "",
        "## Chunks",
        "",
        *_table(["chunk", "start_utc", "end_utc", "fetched", "pages", "rows", "stepped_down"],
                [[p["chunk"], p["start_utc"], p["end_utc"], f"{p['started_utc']} → {p['finished_utc']}",
                  p["pages"], p["rows"], p["stepped_down"]] for p in provs]
                + [["**total**", "", "", "", "", totals["rows"], ""]]),
        "",
        *_table(["chunk", "raw_sha256", "raw_bytes", "parquet_sha256", "parquet_bytes", "archive_sha256",
                 "archive_bytes"],
                [[p["chunk"], p["raw_sha256"], p["raw_bytes"], p["parquet_sha256"], p["parquet_bytes"],
                  p["archive_sha256"], p["archive_bytes"]] for p in provs]
                + [["**total**", "", totals["raw_bytes"], "", totals["parquet_bytes"], "",
                    totals["archive_bytes"]]]),
        "",
        "## Storage settings",
        "",
        *(line for field in STORAGE_SETTINGS for line in _by_value(provs, field)),
        "",
        "`level` is the zstd compression level, used for both the Parquet files and the archive.",
        "",
        "## Author hashing",
        "",
        *_by_value(provs, "hash_scheme"),
        "- `author_key` converts the salt to bytes as UTF-8; the key is never recorded.",
        "",
        "## Cleaning rules",
        "",
        "See `docs/decisions-log.md`: the 2026-09-29 entries (cleaning rules, author hashing) and the "
        "2026-11-26 entries (text kept as written, author-hashed archive, author flair kept). The build "
        "plan is `docs/plans/r1-arctic-fetch.md`.",
        "",
        "## Match test (Step 8)",
        "",
        "See the `docs/decisions-log.md` 2026-11-26 entry on the match test. On 2016-10-01, the script "
        "found 46,732 comment ids and the browser-tool reference 46,574; 0 reference ids were missing and "
        "there were 158 extras (0.34%), all at seconds shared with another comment, each confirmed when its "
        "second was queried alone. A `limit=100` run and a killed-then-resumed run gave the identical set.",
        "",
        "## Checks run for this draft",
        "",
        *_table(["kind", "files", "rows", "duplicate ids", "rows outside their chunk", "lowest day", "peak day"],
                [[kind, k["files"], k["rows"], k["duplicate_ids"], k["rows_outside_window"],
                  f"{summary[kind]['lowest_day']['date']} ({summary[kind]['lowest_day']['count']})",
                  f"{summary[kind]['peak_day']['date']} ({summary[kind]['peak_day']['count']})"]
                 for kind, k in checks["kinds"].items()]),
        "",
        "- Every file's row count matches its provenance, and every `created_utc` falls in its chunk's "
        "[start, end), so the corpus lies in [2016-09-01, 2017-01-01).",
        "- No `.jsonl` is left in `data/staging/`.",
        "- Daily counts per UTC day: `daily_counts.csv`; plot: `daily_counts.png`.",
        "",
        "## Browser-tool comparison",
        "",
        "Window is each file's first to last `created_utc`, inclusive. Extras are corpus ids in that window "
        "that the browser-tool file lacks.",
        "",
        *_table(["file", "kind", "rows", "distinct ids", "window", "corpus ids in window", "missing from corpus",
                 "removed from source", "extras", "extras rate"],
                [[f["file"], f["kind"], f["rows"], f["distinct_ids"], " → ".join(f["window_utc"]),
                  f["corpus_ids_in_window"], f["missing_from_corpus"], len(f["removed_from_source"]), f["extras"],
                  f"{f['extras_rate']:.2%}"]
                 for f in comparison["files"]]),
        "",
        "## Removed from the source",
        "",
        *_removed_section(comparison),
        "",
        "## Superseded files",
        "",
        "These `data/raw/` files are superseded by this corpus. Delete them by hand only after decision C is "
        "settled and the Pilot no longer reads them (they hold usernames).",
        "",
        *_table(["file", "bytes", "sha256"], [[s["file"], s["bytes"], s["sha256"]] for s in comparison["superseded"]]),
        "",
    ]
    return "\n".join(lines)


def _verify_summary(verify: dict) -> dict:
    return {**verify, "verified": len(verify["verified"])}


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="python -m pp.corpus_report",
                                     description="Check the finished corpus across months, write daily counts, "
                                                 "compare against the browser-tool files, and draft MANIFEST.md.")
    parser.add_argument("--data-root", help="data root to report on instead of data/")
    return parser


def main(argv: list[str] | None = None) -> int:
    try:
        args = _parser().parse_args(argv)
    except SystemExit as e:
        return e.code if isinstance(e.code, int) else 1
    data_root = Path(args.data_root) if args.data_root else af.DATA_ROOT
    verify = af.verify_corpus(data_root)
    if not verify["ok"] or verify["missing"]:
        print(json.dumps({"verify": verify, "written": []}, indent=2))
        return 1

    corpus = data_root / CORPUS
    checks = corpus_checks(data_root)
    counts = daily_counts(data_root)
    write_daily_counts_csv(corpus / "daily_counts.csv", counts)
    plot_daily_counts(corpus / "daily_counts.png", counts)
    written = [str(CORPUS / "daily_counts.csv"), str(CORPUS / "daily_counts.png")]
    summary = daily_summary(counts)
    comparison = browser_comparison(data_root, af.make_session(), time.sleep)
    problems = checks["problems"] + comparison["problems"]

    manifest = corpus / "MANIFEST.md"
    if problems:
        manifest_status = "not written: checks failed"
    else:
        text = build_manifest(data_root, checks, summary, comparison, af.now_iso()[:10])
        try:
            # "x" makes the existence check and the create one OS call, so an edited draft is never clobbered.
            with open(manifest, "x", encoding="utf-8") as f:
                f.write(text)
            manifest_status = "written"
            written.append(str(CORPUS / "MANIFEST.md"))
        except FileExistsError:
            manifest_status = "exists, not rewritten"

    print(json.dumps({"verify": _verify_summary(verify), "corpus_checks": checks["kinds"],
                      "daily_counts": summary, "browser_comparison": comparison, "problems": problems,
                      "manifest": manifest_status, "written": written}, indent=2))
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
