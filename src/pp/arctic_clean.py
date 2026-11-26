import io
import json
from collections.abc import Callable, Iterable, Iterator
from itertools import batched, islice, zip_longest
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

from pp.arctic_common import Report, Subreddit
from pp.hashing import hash_author

COMMENT_FIELDS = frozenset({
    "id", "body", "link_id", "parent_id", "score", "controversiality", "distinguished", "stickied",
    "gilded", "author", "created_utc", "retrieved_on", "edited", "name", "permalink", "ups",
    "subreddit", "subreddit_id", "author_flair_text", "author_flair_css_class",
})
POST_FIELDS_REQUIRED = frozenset({
    "id", "title", "selftext", "url", "domain", "num_comments", "score", "gilded", "distinguished",
    "locked", "link_flair_text", "link_flair_css_class", "media", "author", "created_utc",
    "retrieved_on", "edited", "name", "ups", "downs", "is_self", "subreddit", "subreddit_id",
    "archived", "contest_mode", "hide_score", "quarantine", "saved", "spoiler", "stickied",
    "upvote_ratio", "permalink", "over_18", "author_flair_text", "author_flair_css_class",
    "secure_media", "media_embed", "secure_media_embed", "thumbnail",
})
POST_FIELDS_OPTIONAL = frozenset({"preview", "post_hint"})
POST_FLAGS_FALSE = ("archived", "contest_mode", "hide_score", "quarantine", "saved", "spoiler", "stickied")

TIMESTAMP = pa.timestamp("s", tz="UTC")

COMMENT_SCHEMA = pa.schema([
    ("id", pa.string()),
    ("author_hash", pa.string()),
    ("created_utc", TIMESTAMP),
    ("retrieved_on", TIMESTAMP),
    ("body", pa.string()),
    ("link_id", pa.string()),
    ("parent_id", pa.string()),
    ("score", pa.int64()),
    ("controversiality", pa.int64()),
    ("distinguished", pa.string()),
    ("stickied", pa.bool_()),
    ("gilded", pa.int64()),
    ("is_edited", pa.bool_()),
    ("edited_utc", TIMESTAMP),
    ("author_flair_text", pa.string()),
    ("author_flair_css_class", pa.string()),
])
POST_SCHEMA = pa.schema([
    ("id", pa.string()),
    ("author_hash", pa.string()),
    ("created_utc", TIMESTAMP),
    ("retrieved_on", TIMESTAMP),
    ("title", pa.string()),
    ("selftext", pa.string()),
    ("url", pa.string()),
    ("domain", pa.string()),
    ("num_comments", pa.int64()),
    ("score", pa.int64()),
    ("gilded", pa.int64()),
    ("distinguished", pa.string()),
    ("locked", pa.bool_()),
    ("link_flair_text", pa.string()),
    ("link_flair_css_class", pa.string()),
    ("media", pa.string()),
    ("is_edited", pa.bool_()),
    ("edited_utc", TIMESTAMP),
    ("author_flair_text", pa.string()),
    ("author_flair_css_class", pa.string()),
])

MAX_PROBLEMS = 100


class SchemaDrift(Exception):
    def __init__(self, field: str, id: str | None):
        self.field = field
        self.id = id
        super().__init__(f"schema drift on id {id}: field {field!r} is unexpected or missing")


class RuleViolation(Exception):
    def __init__(self, field: str, id: str | None, check: str):
        self.field = field
        self.id = id
        self.check = check
        super().__init__(f"rule violation on id {id}: field {field!r} failed check {check}")


def d6(record) -> str:
    return json.dumps(record, ensure_ascii=False, separators=(",", ":"))


def iter_jsonl(path: Path) -> Iterator[dict]:
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            yield json.loads(line)


def split_edited(v) -> tuple[bool, int | None]:
    if v is False:
        return False, None
    if v is True:
        return True, None
    if isinstance(v, (int, float)):
        return True, int(v)
    raise TypeError(f"edited has unexpected type {type(v).__name__}")


def _check_fields(raw: dict, required: frozenset, optional: frozenset = frozenset()) -> None:
    rid = raw.get("id")
    extra = raw.keys() - required - optional
    if extra:
        raise SchemaDrift(min(extra), rid)
    missing = required - raw.keys()
    if missing:
        raise SchemaDrift(min(missing), rid)


def _check(ok: bool, field: str, rid: str, check: str) -> None:
    if not ok:
        raise RuleViolation(field, rid, check)


def _check_subreddit(raw: dict, sub: Subreddit) -> None:
    rid = raw["id"]
    _check(raw["subreddit"] == sub.name, "subreddit", rid, "== chunk subreddit name")
    _check(raw["subreddit_id"] == sub.id, "subreddit_id", rid, "== chunk subreddit id")


def _edited(raw: dict) -> tuple[bool, int | None]:
    _check(isinstance(raw["edited"], (bool, int, float)), "edited", raw["id"], "is bool or number")
    return split_edited(raw["edited"])


def clean_comment(raw: dict, key: bytes, sub: Subreddit) -> dict:
    _check_fields(raw, COMMENT_FIELDS)
    rid = raw["id"]
    _check(raw["name"] == "t1_" + rid, "name", rid, "== 't1_' + id")
    _check(raw["permalink"] == f"/r/{sub.name}/comments/{raw['link_id']}/{rid}", "permalink", rid,
           "== /r/<subreddit>/comments/<link_id>/<id>")
    _check(raw["ups"] == raw["score"], "ups", rid, "== score")
    _check_subreddit(raw, sub)
    is_edited, edited_utc = _edited(raw)
    return {
        "id": rid,
        "author_hash": hash_author(raw["author"], key),
        "created_utc": raw["created_utc"],
        "retrieved_on": raw["retrieved_on"],
        "body": raw["body"],
        "link_id": raw["link_id"],
        "parent_id": raw["parent_id"],
        "score": raw["score"],
        "controversiality": raw["controversiality"],
        "distinguished": raw["distinguished"],
        "stickied": raw["stickied"],
        "gilded": raw["gilded"],
        "is_edited": is_edited,
        "edited_utc": edited_utc,
        "author_flair_text": raw["author_flair_text"],
        "author_flair_css_class": raw["author_flair_css_class"],
    }


def clean_post(raw: dict, key: bytes, sub: Subreddit) -> dict:
    _check_fields(raw, POST_FIELDS_REQUIRED, POST_FIELDS_OPTIONAL)
    rid = raw["id"]
    _check(raw["name"] == "t3_" + rid, "name", rid, "== 't3_' + id")
    _check(raw["ups"] == raw["score"], "ups", rid, "== score")
    _check(raw["downs"] == 0, "downs", rid, "== 0")
    _check(raw["is_self"] == (raw["domain"] == f"self.{sub.name}"), "is_self", rid,
           "== (domain == 'self.<subreddit>')")
    _check_subreddit(raw, sub)
    for flag in POST_FLAGS_FALSE:
        _check(raw[flag] is False, flag, rid, "is False")
    is_edited, edited_utc = _edited(raw)
    return {
        "id": rid,
        "author_hash": hash_author(raw["author"], key),
        "created_utc": raw["created_utc"],
        "retrieved_on": raw["retrieved_on"],
        "title": raw["title"],
        "selftext": raw["selftext"],
        "url": raw["url"],
        "domain": raw["domain"],
        "num_comments": raw["num_comments"],
        "score": raw["score"],
        "gilded": raw["gilded"],
        "distinguished": raw["distinguished"],
        "locked": raw["locked"],
        "link_flair_text": raw["link_flair_text"],
        "link_flair_css_class": raw["link_flair_css_class"],
        "media": None if raw["media"] is None else d6(raw["media"]),
        "is_edited": is_edited,
        "edited_utc": edited_utc,
        "author_flair_text": raw["author_flair_text"],
        "author_flair_css_class": raw["author_flair_css_class"],
    }


def write_parquet(records: Iterable[dict], path: Path, schema: pa.Schema, level: int = 19,
                  data_page_size: int = 8 * 1024 * 1024, batch_rows: int = 100_000) -> int:
    # D11, chosen by James 2026-11-26 from a one-month measurement: 154.5 MB, 94 s, 774 MB peak RAM.
    rows = 0
    with pq.ParquetWriter(path, schema, compression="zstd", compression_level=level,
                          data_page_size=data_page_size) as writer:
        for batch in batched(records, batch_rows):
            table = _to_table(list(batch), schema, rows)
            writer.write_table(table, row_group_size=batch_rows)
            rows += table.num_rows
    return rows


def _to_table(batch: list[dict], schema: pa.Schema, first_row: int) -> pa.Table:
    # pyarrow's conversion errors quote the offending value, which must never reach a log.
    try:
        return pa.Table.from_pylist(batch, schema=schema)
    except (pa.ArrowInvalid, pa.ArrowTypeError):
        pass
    for field in schema:
        try:
            pa.array([r[field.name] for r in batch], type=field.type)
        except (pa.ArrowInvalid, pa.ArrowTypeError):
            raise ValueError(f"rows {first_row + 1}-{first_row + len(batch)}: field {field.name} "
                             "does not convert to the declared type") from None
    raise ValueError(f"rows {first_row + 1}-{first_row + len(batch)}: do not convert to the declared schema") from None


def _report(problems: list[str], rows: int, details: dict) -> Report:
    details["problems_total"] = len(problems)
    return Report(ok=not problems, rows=rows, problems=problems[:MAX_PROBLEMS], details=details)


def _same_type_after_round_trip(stored: pa.DataType, declared: pa.DataType) -> bool:
    # Parquet has no seconds unit, so timestamp[s] is stored and read back as timestamp[ms].
    if pa.types.is_timestamp(stored) and pa.types.is_timestamp(declared):
        return stored.tz == declared.tz
    return stored == declared


def _epoch_seconds(schema: pa.Schema) -> pa.Schema:
    return pa.schema([(f.name, pa.int64() if pa.types.is_timestamp(f.type) else f.type) for f in schema])


def _same(got, want) -> bool:
    # Typed: a raw float the write stored as an int (12.0 -> 12) must not compare equal.
    return type(got) is type(want) and got == want


PARQUET_READ_ERRORS = (OSError, pa.ArrowException, UnicodeDecodeError)


def verify_parquet(raw_jsonl: Path, parquet: Path, clean_fn: Callable[[dict], dict],
                   schema: pa.Schema) -> Report:
    problems: list[str] = []
    try:
        parquet_file = pq.ParquetFile(parquet)
    except PARQUET_READ_ERRORS:
        return _report(["parquet file unreadable"], 0, {})
    if parquet_file.schema_arrow.names != schema.names:
        problems.append("parquet columns differ from the declared schema")
        return _report(problems, parquet_file.metadata.num_rows, {})
    for stored, declared in zip(parquet_file.schema_arrow, schema):
        if not _same_type_after_round_trip(stored.type, declared.type):
            problems.append(f"field {declared.name}: stored type differs from the declared schema")
    if problems:
        return _report(problems, parquet_file.metadata.num_rows, {})

    epoch_schema = _epoch_seconds(schema)
    raw_records = iter_jsonl(raw_jsonl)
    raw_rows = parquet_rows = 0
    batches = parquet_file.iter_batches()
    while True:
        try:
            batch = next(batches, None)
        except PARQUET_READ_ERRORS:
            problems.append(f"parquet unreadable after row {parquet_rows}")
            break
        if batch is None:
            break
        try:
            actual = pa.Table.from_batches([batch]).cast(schema).cast(epoch_schema).to_pylist()
        except PARQUET_READ_ERRORS:
            problems.append(f"rows {parquet_rows + 1}-{parquet_rows + batch.num_rows}: "
                            "do not read back as the declared schema")
            parquet_rows += batch.num_rows
            continue
        expected = [clean_fn(r) for r in islice(raw_records, len(actual))]
        for got, want in zip(actual, expected):
            raw_rows += 1
            if got["id"] != want["id"]:
                problems.append(f"line {raw_rows}: id {want['id']} expected, parquet has id {got['id']}")
                continue
            for name in schema.names:
                if not _same(got[name], want[name]):
                    problems.append(f"line {raw_rows} id {want['id']}: field {name} differs")
        parquet_rows += len(actual)
    raw_rows += sum(1 for _ in raw_records)
    if raw_rows != parquet_rows:
        problems.append(f"row count: raw {raw_rows}, parquet {parquet_rows}")
    return _report(problems, parquet_rows, {"raw_rows": raw_rows, "parquet_rows": parquet_rows})


def archive_line(raw: dict, key: bytes) -> str:
    return d6({
        ("author_hash" if k == "author" else k): (hash_author(v, key) if k == "author" else v)
        for k, v in raw.items()
    })


def write_archive(raw_jsonl: Path, archive: Path, key: bytes, level: int = 19,
                  chunk_bytes: int = 8 * 1024 * 1024) -> int:
    codec = pa.Codec("zstd", compression_level=level)
    written = 0
    buffer = bytearray()
    with open(raw_jsonl, encoding="utf-8") as src, open(archive, "wb") as dst:
        for line in src:
            buffer += (archive_line(json.loads(line), key) + "\n").encode("utf-8")
            if len(buffer) >= chunk_bytes:
                written += dst.write(codec.compress(bytes(buffer), asbytes=True))
                buffer.clear()
        if buffer:
            written += dst.write(codec.compress(bytes(buffer), asbytes=True))
    return written


def verify_archive(raw_jsonl: Path, archive: Path, key: bytes) -> Report:
    problems: list[str] = []
    raw_rows = archive_rows = 0
    try:
        with open(raw_jsonl, encoding="utf-8") as src, \
                io.BufferedReader(pa.CompressedInputStream(pa.OSFile(str(archive)), "zstd")) as arc:
            for raw_line, archived in zip_longest(src, arc):
                raw_rows += raw_line is not None
                archive_rows += archived is not None
                if raw_line is None or archived is None:
                    continue
                raw = json.loads(raw_line)
                if archived != (archive_line(raw, key) + "\n").encode("utf-8"):
                    problems.append(f"line {raw_rows} id {raw.get('id')}: archived line differs")
    except OSError:
        problems.append(f"archive stream unreadable after line {archive_rows} (truncated or corrupt)")
    if raw_rows != archive_rows:
        problems.append(f"line count: raw {raw_rows}, archive {archive_rows}")
    return _report(problems, archive_rows, {"raw_rows": raw_rows, "archive_rows": archive_rows})
