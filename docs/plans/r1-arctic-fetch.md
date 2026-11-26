> **Note, 2026-11-09.** This is the specification for the **data pipeline (Stage 2)**. Claude builds
> it (decisions log 2026-11-09), so "James writes the code" below no longer applies. The steps,
> tests, and rules stand as the specification. Decisions A and B in `../START-HERE.md` come first,
> and B may change the "only the cleaned corpus is kept" rule. Real downloads run on James's Mac,
> because Claude's workspace cannot reach Arctic Shift.

> **CONFIRMED 2026-09-29.** Written 2026-09-29 from `docs/briefs/arctic-fetch-script-brief.md`, then
> revised the same day. Revised because the browser-tool files were found to be missing records,
> and because James chose to store cleaned data only. The governing log entries are dated
> 2026-09-29 and are **not yet reviewed by James**. Review them before Step 1.

## 2026-11-26 revision (build plan)
Approved by James 2026-11-26 after an adversarial review. **Where this section and the rest of the
file disagree, this section wins.** Everything it does not change is built as written below.

### Facts corrected or added (spec facts table)

| Fact | Evidence (2026-11-26) |
|---|---|
| Reachable from Claude's workspace | probes returned `d88zq4l`, 20 fields |
| Default order is **descending**; `sort=asc` must always be sent | no-sort window returned …008, …002, …000 |
| The timeout body `{"data":null,"error":"Timeout…"}` arrives with **HTTP 422** (status may vary) | one-day `limit=auto` query; not reproducible on retry, load-dependent |
| A float `after` → 400 + JSON validation error | probe |
| `created_utc`, `retrieved_on` are ints on every row | all 2.5M comments + 158,816 posts |
| Max comments in one second: 28 | full Sep–Oct file |
| **Comment author flair: 4.9% overall, ~13.5% from Oct 1** (not "16 of 300k") | full-file count; the 300k sample was all pre-Oct |
| zstd on the 30-day Sep–Oct comment file: 1.34 GB → 161 MB | measured; projects to **0.7–1.0 GB** for the four-month archive |
| Parquet has no seconds unit: `timestamp[s, UTC]` reads back as `ms` | pyarrow 26.0.1 + pandas 3.0.5 |
| `CompressedOutputStream` takes no level; `pa.Codec("zstd", compression_level=19).compress()` works | pyarrow 26.0.1 |
| A `*.parquet.tmp` inside the corpus folder is read by `pd.read_parquet` (rows doubled) | reproduced |

### Changes to the spec

**1. Subreddit as a parameter (scope option 2).** `Subreddit(name, id)`, `SUBREDDITS = {politics}`,
chunk keys `politics/<kind>-<month>`. Every check that names politics becomes a function of the
subreddit. **Every per-chunk path is derived from the chunk key**: corpus, archive, provenance,
checkpoint, log, temp `.jsonl`, `.tmp`. `load_checkpoint` refuses a mismatched `chunk` as well as
mismatched bounds. Step 1 test: all derived paths are distinct. Not done: per-year field sets
(SchemaDrift stops the run; a new set is a new log entry).

**2. Author-hashed raw archive (log B).** `data/archive/arctic_shift/<sub>/<kind>-<month>.jsonl.zst`.
Each line is the raw record with `author` renamed **in place** to `author_hash` (hashed), all else
unchanged, serialized with D6. Written as ~8 MB chunks via `pa.Codec("zstd", 19).compress`, read
back with `pa.CompressedInputStream`. `verify_archive` compares **bytes**: each archived line equals
D6(expected), with expected rebuilt in verify from the raw line. This catches type changes
(True→1), key order, truncation and dropped frames (line count). Provenance gains `archive_sha256`
and `archive_bytes`, and so does the Step 12 manifest list.

**3. `get_page` classification order** (the spec's body-first order made 429/5xx never retried,
and its Step 3 tests contradicted each other):
1. `error` contains "Timeout", at any status → `ServerTimeout`
2. 429 → `RateLimited`; 5xx, client timeout, connection error → `Transient`, whatever the body
3. 200 with `data` a list → return it
4. anything else → `BadResponse` (fatal)

Exact params: `subreddit, after, before, limit, sort=asc`. With no `sort`, `FakeArctic` returns
**descending**, as the real API does, so a dropped `sort` fails the tests. The 422 "Change 4"
from rev 1 is deleted: a 422 timeout is rule 1.

**4. Stop rule** (the spec's `after=T, limit=1` probe could declare "done" with records still unfetched
in a busy second): a page with no new records means done **only if `len(page)` is less than the
request's floor** (L for `limit=L`, 100 for `auto`); otherwise `StuckSecond`. The Step 5 stuck test
runs with `limit=7`; two variants, with and without later records.

**5. Crash safety and finishing:**
- No checkpoint → open the `.jsonl` with `"w"`.
- On resume, a file shorter than `bytes_written` → raise, never truncate upward. New decision rule:
  if `verify_raw` fails or the file is short, delete that chunk's staging `.jsonl` and checkpoint
  and fetch again.
- fsync each checkpoint temp file before `os.replace`.
- **Outputs are not trusted across a restart.** On resume past `fetched`, delete both `.tmp` files
  and rebuild them from the `.jsonl`; both verifies run in the same process right before the renames.
  The archive and clean steps run in one process (no persisted `archived` stage).
- Order: fsync outputs → `os.replace` both (overwriting is fine) → provenance → save `done` → delete
  the `.jsonl`. `run` on a `done` chunk deletes any leftover `.jsonl` or `.tmp` and makes zero calls.
- **Every `.tmp` lives in `data/staging/`** (same volume, so the rename is still atomic). It is
  never written inside `corpus/` or `archive/`.

**6. Timestamps.** Schema stays `timestamp("s", tz="UTC")`, and `clean_*` emits ints. Step 10 asserts
a read-back of `datetime64[ms, UTC]`, plus a pinned value: `d88zq4l` reads back as
2016-10-01T00:00:00Z. `verify_parquet` casts the read-back table to the declared schema before
comparing.

**7. D11 restated.** With `ParquetWriter`, row-group size = `batch_rows`, and memory scales with it
(~340 MB at 50k, ~790 MB at 250k for a 2.1M-row month). The choice is offered as batch_rows ∈ {50k, 100k,
250k} × level ∈ {10, 19} × page size ∈ {1 MB, 8 MB}, with measured size, time and RAM. The "one group
per file" option is dropped.

**2b. Author flair kept** (log 2026-11-26): `author_flair_text`, `author_flair_css_class` are
*keep* for both kinds. Comments 16 columns, posts 20.

**2c. Archive size cutoff** (log B): 1.5 GB for the four months. After Night 1 (which includes
November), a helper projects the total from `archive_bytes`; over 1.5 GB → stop before Night 2 and
ask James. No automatic deletion.

**2d. Fetch early** (James, 2026-11-26): `fetch <chunk>` with no `--out` writes to the same
staging paths and checkpoint that `run` uses, so a chunk fetched early is resumed by `run` at stage
`fetched`. Real fetches may start as soon as the match test passes.

**8. Small fixes.** `author_key(salt: str) -> bytes` (UTF-8) in `hashing.py`, the only conversion,
named in the manifest. `fetch --limit {auto,100}` for Step 8.4. Logs and reports carry only status,
line number, id and field name; for a bad response, status, length, and a short `error` string;
never `data`. The Step 9 no-value assertion is extended to the verify reports. Match-test raw goes
in one staging folder and is deleted after the D11 measurement. For D11 only, it may be cleaned
with a test key into scratch.

### Who does what

| Spec step | Claude | James |
|---|---|---|
| 0 | pin pyarrow 26.0.1, add a `pytest` dev extra, install | review the log entries; back up the salt; D1 User-Agent |
| 1–7 | code + tests (no real request until D1 is set) | review; explain each piece back |
| 8 match test | runs it from the workspace; reports the extras count | reads the result |
| 9–10 | code + tests; D11 measurement | picks D11 (log entry) |
| 11 real runs | — | Mac, `caffeinate`; posts by day, comments over two nights |
| 12 | helper that drafts MANIFEST.md + the daily-count plot | reviews; deletes the browser-tool files **only after decision C is settled and Stage 1 no longer reads them** |

**Backups (hard rule 7):** `data/corpus/` (with provenance) and `data/archive/` only. Never
`data/staging/` or `data/raw/`. Step 12 Done also checks that `data/staging/` holds no `.jsonl`.

Commits are proposed after Step 8 and after Step 10, each message confirmed by James.

### Decision rules for the build

- This plan and the spec disagree → this plan wins.
- Library functions take `key: bytes`; only `main()` imports `config`; tests never import it.
- Pre-existing empty `cli.py`, `db.py`, `tests/test_db.py`: left alone.
- Out of scope: row filtering, masking text, other subreddits or years, database ingestion, snope
  detection (James's code).
- Stop and ask: the match test finds a reference id the script lacks; a probe contradicts the
  facts table; any RuleViolation or SchemaDrift on real data.

---

# R1 sub-plan: fetch and clean the Arctic Shift corpus

**Replaces:** week-03 Block 1 in full (the browser download, verification, the 2016-12-31
re-pull, and the manifest), and moves part of Block 3 earlier (the de-duplication and field
cleaning that Block 3 would otherwise do).
**Feeds:** week-03 Block 3, which reads the Parquet corpus directly.
**Size:** about 11 h of active work, plus two unattended nights.
**James writes the code.** This plan gives signatures, behavior, rules, and tests. It gives no
implementations.

## What this produces

One command per chunk, `python -m pp.arctic_fetch run <chunk>`, takes a month from the API to a
finished Parquet file with nothing done by hand in between:

```
fetch (resumable, temp .jsonl) ─► verify raw ─► sha256 raw ─► clean ─► write Parquet (.tmp)
   ─► verify Parquet against raw, row by row ─► rename into the corpus ─► delete temp .jsonl
```

```
data/corpus/arctic_shift/
  comments/subreddit=politics/2016-09.parquet … 2016-12.parquet
  posts/subreddit=politics/2016-09.parquet    … 2016-12.parquet
  provenance/<kind>-<month>.json      # written by the pipeline: raw sha256, counts, bounds, versions
  MANIFEST.md                         # written by James from the provenance files
data/staging/arctic_shift/            # temp .jsonl, checkpoints, logs; empty when done except logs
```

`pd.read_parquet("data/corpus/arctic_shift/comments")` reads every month as one table. The
`subreddit=politics` folder is read back as a `subreddit` column.

**Only the cleaned corpus is kept.** The raw `.jsonl` exists only while a chunk is in progress.
Its sha256 is recorded, and it is deleted once the Parquet file has been checked against it. So
**every cleaning rule is permanent**. That is why each dropped field is either checked on every
row to be derivable or constant, or listed as a loss you have chosen.

---

## API facts, probed 2026-09-29

| Fact | Evidence | Status |
|---|---|---|
| Response is `{"data": [ ... ]}` | top-level keys = `['data']` | **Confirmed** |
| `after` is **exclusive** (`created_utc > after`) | `after=1475280000` left out `d88zq4l`, created at exactly 1475280000 | **Confirmed** |
| `before` is **exclusive** (`created_utc < before`) | `before=1475280002` left out `d88zq6s`, created at 1475280002 | **Confirmed** |
| So an inclusive start `S` is `after=S-1`, and an exclusive end `E` is `before=E` | follows from the two rows above | Derived |
| `limit` is 1–100 or `auto` (100–1000) | README; `auto` returned 132 | **Confirmed** (varies by load) |
| `sort=asc` orders by `created_utc` | README; probe | Confirmed |
| Leaving out `fields` returns the same 20 comment fields, with the same values, as the browser-tool file | `d88zq4l` compared key by key | **Confirmed** |
| `X-RateLimit-Reset` is in seconds; `X-RateLimit-Reset-At` is in **milliseconds** | `reset: 49`, `reset-at: 1790706600000` | **Confirmed** |
| An overloaded query returns `{"data": null, "error": "Timeout. Maybe slow down a bit"}` | James, 2026-09-29, on a `body=snopes` query | **Confirmed body; HTTP status unknown** |
| The ordering of comments within a second is stable across requests | not checked | **Assumed.** The design does not depend on it |
| **The browser tool loses records** | In the 70-minute overlap of the two browser-tool comment files, 9 records are in one file but not the other. The API returns all 9. Seven sit at seconds shared with other comments (the page-break tie loss). Two sit at exactly 00:00:00, the start boundary (the exclusive `after`) | **Confirmed.** Roughly 0.3% loss in that sample. **All four months are re-fetched with the script** |

---

## Design

### The cursor: overlap by one second, de-duplicate on id

The script keeps a cursor `(T, seen)`: `T` is the newest timestamp written, and `seen` is the set
of every id already written *at* `T`. Every request uses `after=T-1`, so second `T` comes back in
full, and records whose id is in `seen` are dropped. It starts at `T = start` with `seen = ∅`, so
the first request is `after=start-1`, and the start is inclusive with no special case.

```
page ends partway through second T          next request: after = T-1
 ... T-1  T  T  T |  T  T  T+1 ...     →    T  T  T  T  T  T+1 ...
            ^^^^^ written, ids in seen       └ dropped ┘ └ new ──┘
```

This fixes exactly the two losses found in the browser-tool files. With no overlap, comments at
`T` past the page break are skipped. Keeping every id at `T`, rather than only the last page's,
covers a busy second that spans several pages, and within-second order that isn't stable.

**Stopping.** A page with no new records means one of two things. Either the chunk is finished,
or one second holds more records than one page can carry, so the cursor can never move past it.
Probe once with `after=T, limit=1`. If that is empty, the chunk is done. If not, raise
`StuckSecond(T)`. Never loop.

**Rejected:** `after=T` with no overlap (the browser tool's loss); fixed time windows (a window can
still exceed a page); `/comments/tree` per post (about 158k requests).

### Crash safety: the checkpoint records a byte offset

Per page: (1) append the lines, flush, and `os.fsync`; (2) save the checkpoint atomically (write a
temp file, then `os.replace`), including `bytes_written`. **On resume, truncate the temp
`.jsonl` to `bytes_written` first.** That removes a half-written line, or a page that was written
but not checkpointed.

The checkpoint also holds `stage`: `fetching` → `fetched` → `cleaned` → `done`. `run` picks up
at whichever stage it is in. A crash while writing Parquet leaves only a `.tmp`, which is deleted
and rewritten from the temp `.jsonl`. That is cheap, because the `.jsonl` isn't deleted until
`done`.

### Cleaning rules (D10), as approved 2026-09-29

Four kinds of rule. **Kept** fields pass through unchanged. **Transformed** fields change form
without losing information. **Dropped, checked** fields are removed only after every row has
passed a check showing they are derivable or constant; if any row fails, the chunk stops before
anything is written. **Dropped, chosen** fields are removed knowingly, as a loss.

**Comments** (20 fields in, 14 columns out):

| Field | Rule | Check or evidence |
|---|---|---|
| `id`, `body`, `link_id`, `parent_id`, `score`, `controversiality`, `distinguished`, `stickied`, `gilded` | keep | — |
| `author` | → `author_hash` = `hash_author(author)` (D9) | every string is hashed, including `[deleted]`; null stays null |
| `created_utc` | → `timestamp[s, tz=UTC]`, same name | the type prevents it being read as local time (rule 6) |
| `retrieved_on` | → `timestamp[s, tz=UTC]`, same name | provenance: `score` is as of this time |
| `edited` | → `is_edited: bool` + `edited_utc: timestamp[s, UTC] \| null` | `false` → (False, null); an int or float → (True, that time); `true` → (True, null) |
| `name` | drop, checked | `== "t1_" + id` (300k of 300k in the sample) |
| `permalink` | drop, checked | `== f"/r/politics/comments/{link_id}/{id}"` (300k of 300k) |
| `ups` | drop, checked | `== score` (300k of 300k) |
| `subreddit`, `subreddit_id` | drop, checked; moved to the folder path | `== ("politics", "t5_2cneq")`; the manifest records the id |
| `author_flair_text`, `author_flair_css_class` | drop, chosen | 16 of 300k non-null; user-written, possibly identifying |

**Posts** (41 fields in: 39 on every post, plus `preview` and `post_hint` on 51,091 of 158,816; 18 columns out; evidence from all 158,816 posts on disk):

| Field | Rule | Check or evidence |
|---|---|---|
| `id`, `title`, `selftext`, `url`, `domain`, `num_comments`, `score`, `gilded`, `distinguished`, `locked`, `link_flair_text`, `link_flair_css_class` | keep | link flair is set by moderators, and r/politics uses it for labels like altered headlines |
| `media` | keep, as JSON text | for link posts it can carry embedded content (e.g. a tweet) that a snope targets |
| `author`, `created_utc`, `retrieved_on`, `edited` | as for comments | — |
| `name` | drop, checked | `== "t3_" + id` (all) |
| `ups`, `downs` | drop, checked | `ups == score`, `downs == 0` (all) |
| `is_self` | drop, checked | `== (domain == "self.politics")` (all) |
| `subreddit`, `subreddit_id` | drop, checked; moved to the folder path | as for comments (all) |
| `archived`, `contest_mode`, `hide_score`, `quarantine`, `saved`, `spoiler`, `stickied` | drop, checked | `is False` (all 158,816) |
| `upvote_ratio` | drop, chosen | always `1`, so it carries no information in this archive |
| `permalink` | drop, chosen | starts `/r/politics/comments/{id}/` (all); loses only the title slug |
| `over_18` | drop, chosen | 140 posts |
| `author_flair_text`, `author_flair_css_class` | drop, chosen | 4.7% non-null; user-written, possibly partisan self-labels |
| `preview`, `post_hint`, `secure_media`, `media_embed`, `secure_media_embed`, `thumbnail` | drop, chosen | image previews, preview metadata, and embed HTML; `secure_media` matches `media` in only 97.5% of rows |

**Schema drift is fatal.** A raw record with a field that isn't in its table, or missing a
required one, raises `SchemaDrift(field, id)`. For posts, `preview` and `post_hint` are optional.
Every comment field in both browser-tool files (2,535,556 rows) is present on every row, so all of
them are required. Without this, a new field from Arctic Shift would be dropped
silently, and permanently.

**Rows are never dropped.** `[deleted]` and `[removed]` bodies (7% of comments) are what
criterion 1b measures. Bots are filtered at analysis time. Duplicate ids can't occur within a chunk
(the cursor prevents them) or across chunks (their bounds don't overlap), and both are checked.
So there is no cross-file de-duplication pass. If a duplicate is ever found, the run stops.

**Errors never contain values.** `RuleViolation` and `SchemaDrift` carry the field and the record
`id` only, never a username or a body.

### Author hashing (D9)

`hash_author(name, key)` = HMAC-SHA256, keyed with `AUTHOR_HASH_SALT`, over the name in UTF-8,
keeping the first 16 hex characters. Code that needs `[deleted]` or `AutoModerator` hashes the
known string with the same key. **Back up the key before the first real run.** It is permanent:
if it is lost, a later pull can't be linked to these files.

### Parquet (D8)

- One file per kind per month. Written with `pyarrow.parquet.ParquetWriter` in batches, so memory
  stays flat. Explicit schemas (`COMMENT_SCHEMA`, `POST_SCHEMA`), so a type never depends on
  pyarrow's inference from the first batch.
- `compression="zstd"`. The level is set by measuring (D11). Rows stay in `created_utc` order,
  so each row group's min and max statistics let a reader skip by date.
- **Checked against raw before the rename**, in lockstep: the same number of rows, the same `id`
  on every row, and every column equal to its rule applied to the raw record. The rules
  themselves are proven by unit tests. This pass proves the write and read round trip: types,
  nulls, order, and truncation.

### Chunks are calendar months

| Chunk | kind | `start` (incl.) | `end` (excl.) |
|---|---|---|---|
| `comments-2016-09` / `posts-2016-09` | both | `1472688000` (2016-09-01) | `1475280000` |
| `comments-2016-10` / `posts-2016-10` | both | `1475280000` | `1477958400` |
| `comments-2016-11` / `posts-2016-11` | both | `1477958400` | `1480550400` |
| `comments-2016-12` / `posts-2016-12` | both | `1480550400` | `1483228800` (2017-01-01) |
| `match-test` | comments | `1475280000` (2016-10-01) | `1475366400` (2016-10-02) |

Build them from `datetime(..., tzinfo=timezone.utc)`. The Step 1 test checks these numbers.
`match-test` supports `fetch` only. It is never cleaned, and it never goes into the corpus.

---

## Module outline

### `src/pp/arctic_fetch.py`: fetching and the pipeline

```python
BASE_URL = "https://arctic-shift.photon-reddit.com/api"
USER_AGENT = ...                     # D1
CHUNKS: dict[str, Chunk]             # Chunk = (kind, subreddit, start, end, month)

class StuckSecond(Exception): ...
class TooManyFailures(Exception): ...
class BadPage(Exception): ...        # out of order or outside the window
class ServerTimeout(Exception): ...  # {"data": null, "error": "Timeout..."}: retried
class BadResponse(Exception): ...    # any other data-null, error body, or non-JSON: fatal

def select_new(page, cursor_ts, seen, end) -> list[dict]
    # BadPage if any created_utc < cursor_ts or >= end, or the page isn't ascending.
    # Drops records at cursor_ts whose id is in seen.
def advance(new, cursor_ts, seen) -> tuple[int, set[str]]
    # T' = max created_utc in new. If T' == cursor_ts: (T, seen ∪ new ids); else (T', ids at T').
def rate_limit_wait(headers, now, default=60.0) -> float   # Reset (s), else Reset-At (ms), else default; ≥ 1
def backoff(failures, base=2.0, cap=300.0) -> float
def get_page(session, kind, subreddit, after, before, limit) -> list[dict]
    # No `fields` param. Classify the BODY whatever the status: "data" is a list → return it;
    # "error" contains "Timeout" → ServerTimeout; anything else → BadResponse. Then status:
    # 429 → RateLimited(wait); client timeout, connection error, 5xx → Transient; other 4xx → raise.
    # NEVER `data or []`: a timeout would look like the end of the chunk.
def get_page_with_retries(..., sleep=time.sleep, max_failures=8) -> list[dict]
    # All failures count (D5); a success resets the count. After 2 ServerTimeouts in a row,
    # limit → 100 for the rest of the process (logged once). BadResponse is never retried.
def append_page(fh, records) -> int                 # write, flush, fsync; return file size
def load_checkpoint(path) -> Checkpoint | None      # refuses mismatched bounds
def save_checkpoint(path, cp) -> None               # tmp + os.replace
    # Checkpoint: chunk, start, end, cursor_ts, seen, bytes_written, pages, records, stage
def fetch_chunk(chunk, staging, session, sleep=time.sleep, log=...) -> Summary
def verify_raw(path, cp) -> Report
    # size == bytes_written; every line parses; count == records; no duplicate ids;
    # min/max created_utc within the bounds; per-hour counts and zero-count hours
def run(chunk, staging, corpus, session, key) -> None
    # Resumes by stage: fetch → verify_raw → sha256 → clean + write .tmp → verify_parquet →
    # rename → write provenance → delete temp .jsonl
def main(argv) -> int
    # fetch <chunk> [--out DIR]   (raw only: the match test and debugging)
    # run <chunk>                 (the whole pipeline)
```

### `src/pp/arctic_clean.py`: rules, schemas, writing, and checking

```python
COMMENT_FIELDS: frozenset[str]                  # all 20 required
POST_FIELDS_REQUIRED: frozenset[str]            # 39
POST_FIELDS_OPTIONAL = frozenset({"preview", "post_hint"})
COMMENT_SCHEMA: pa.Schema; POST_SCHEMA: pa.Schema

class SchemaDrift(Exception): ...    # (field, id)
class RuleViolation(Exception): ...  # (field, id, which check); never a value

def clean_comment(raw: dict, key: bytes) -> dict      # applies the comment table
def clean_post(raw: dict, key: bytes) -> dict         # applies the post table
def split_edited(v) -> tuple[bool, int | None]
def write_parquet(records: Iterable[dict], path: Path, schema, level: int, batch_rows=50_000) -> int
def verify_parquet(raw_jsonl: Path, parquet: Path, clean_fn, key) -> Report
    # lockstep: row count, id per row, every column == clean_fn(raw) (a typed comparison)
```

### `src/pp/hashing.py` (currently a 0-byte placeholder)

```python
def hash_author(name: str | None, key: bytes) -> str | None   # HMAC-SHA256, first 16 hex; None → None
```

**Logs:** a UTC ISO time, the chunk, the stage, the page number, record counts, the cursor `T` as a
UTC datetime, retries, and waits with their reasons. **Never a username, a body, or the key.**

---

## Steps

| # | Step | Hours |
|---|---|---|
| 0 | Setup, review of the log entries, and a key backup | 0.25 |
| 1 | Chunk constants and a test | 0.25 |
| 2 | `select_new` and `advance`, with tests (**the fetch core**) | 0.75 |
| 3 | Rate limits, timeouts, and retries, with tests | 1.25 |
| 4 | `append_page` and the checkpoint, with tests | 0.5 |
| 5 | `fetch_chunk` against a fake API, including resume tests | 1.5 |
| 6 | The `fetch` CLI, logging, and a `caffeinate` dry run | 0.5 |
| 7 | `verify_raw` and `compare_ids`, with tests | 0.5 |
| 8 | **Match test**, redefined for an incomplete reference file | 0.75 |
| 9 | `hash_author`, `clean_comment`, `clean_post`, and the schemas, with tests (**the cleaning core**) | 2.0 |
| 10 | `write_parquet`, `verify_parquet`, `run`, and the level measurement, with tests | 1.5 |
| 11 | Real runs: the posts months, then two nights | 0.5 active |
| 12 | Checks across months, deleting the old files, manifest | 0.75 |
| | **Total active** | **11.0** |

### Step 0 — Setup (0.25 h)
- `pyproject.toml`: add `pyarrow` (pin the version you install) as a main dependency, and
  `pytest` as a `dev` extra. Install both into `.venv`. `zstandard` is no longer needed, because
  Parquet does its own zstd.
- Review the 2026-09-29 log entries and change their review-status lines.
- **Back up `AUTHOR_HASH_SALT`** somewhere separate from the data, such as a password manager.
- **Done:** `pytest --version` and `python -c "import pyarrow"` run in `.venv`, the entries are
  reviewed, and the key is backed up.

### Step 1 — Chunk constants (0.25 h)
- **Test:** each chunk's bounds equal the table; the months tile exactly (each `end` equals the
  next `start`); the first start is 2016-09-01 and the last end is 2017-01-01 UTC.
- **Done:** the test passes.

### Step 2 — `select_new` and `advance` (0.75 h)
Write the tests first.
- Tie in mid-page: cursor `(100, {a,b})`, page `[100:a, 100:b, 100:c, 101:d]` → `[c, d]`, and the
  cursor becomes `(101, {d})`.
- Everything seen: `[100:a, 100:b]` with `{a,b}` → `[]`.
- New records only at `T`: `[100:a, 100:c]` with `{a}` → `[c]`, and the cursor becomes
  `(100, {a,c})`.
- `BadPage` on a record below `cursor_ts`, on one at or above `end`, and on a page that isn't
  ascending.
- **Done:** all of these pass.

### Step 3 — Rate limits, timeouts, and retries (1.25 h)
- `rate_limit_wait`: `Reset: 49` → 49; `Reset-At` in ms → seconds; neither header → the default; a
  value in the past → 1.
- Fake `get` and a recording `sleep`: 503, 503, 200 → the page, with sleeps
  `[backoff(1), backoff(2)]`; 8 × 503 → `TooManyFailures`; a 429 with `Reset: 30` → sleeps 30; a
  404 raises at once.
- The body, tested with both status 200 and status 5xx: the timeout body → `ServerTimeout`, **not**
  `[]`. `{"data": null}`, any other error text, or a non-JSON body → `BadResponse`, never retried.
  `{"data": []}` → `[]`.
- Mixed failures (429, timeout, 503, …) up to 8 → `TooManyFailures`. Seven failures, a success,
  then seven more → no error.
- Step-down: two timeouts in a row → the next call sends `limit=100`, logged once.
- **Done:** all of these pass, and no test sleeps for real.

### Step 4 — Append and checkpoint (0.5 h)
- A checkpoint survives a save and a load. A saved checkpoint is valid JSON. Mismatched bounds
  are refused. `append_page` returns the size, and its lines round-trip.
- **Done:** these pass.

### Step 5 — `fetch_chunk` against a fake API (1.5 h)
`FakeArctic(records, page_size)` in `tests/` behaves like the real API: `after` and `before`
exclusive, ascending, `limit` records per page, `{"data": ...}`. Give it its own tests first.
- **Ties at scale:** 2,000 records with heavy ties and `page_size=7` → the fetched set equals the
  expected set exactly, with no duplicate lines.
- **Boundaries:** records at `start-1`, `start`, `end-1`, and `end` → only `start` and `end-1`
  are kept. That includes a record at exactly `start`, which is the browser tool's second loss.
- **Stuck second:** 20 records in one second with `page_size=7` → `StuckSecond`, in a bounded
  number of calls.
- **Empty window** → an empty file, and the stage becomes `fetched`.
- **Crash mid-run** (the fake raises on its 5th call), then a resume → an exact set, no
  duplicates.
- **Crash between append and checkpoint** (`save_checkpoint` fails once) → the resume truncates,
  and the set is exact.
- **Already fetched** → a second run makes zero calls.
- **Done:** all of these pass.

### Step 6 — The `fetch` CLI and logging (0.5 h)
- `--help` lists the chunks; an unknown chunk exits non-zero; the log goes to
  `data/staging/arctic_shift/<chunk>.log` and to stderr.
- **Done:** `caffeinate -i .venv/bin/python -m pp.arctic_fetch fetch match-test --out <scratch>`
  runs a few pages, Ctrl-C leaves a valid checkpoint, and the log is readable.

### Step 7 — `verify_raw` and `compare_ids` (0.5 h)
- Fixtures: a bad line is reported with its line number; a size that doesn't match; a count that
  doesn't match; a duplicate id; an out-of-bounds record; an empty hour shows up in the
  zero-count hours; `compare_ids` returns the right two difference sets.
- **Done:** these pass.

### Step 8 — The match test (0.75 h). **Nothing runs overnight until this passes.**
The reference file, `r_politics_comments-sep-oct.jsonl`, is known to be missing records, so the
test expects the script to find **more**, never less.
1. `fetch match-test` into a scratch folder.
2. `compare_ids` against the reference, restricted to `[1475280000, 1475366400)`. **Every
   reference id is in the script's set.** Any reference id the script lacks is a script bug:
   stop.
3. For each extra id the script found, query its second alone (`after=t-1, before=t+1,
   limit=100`) and confirm the id comes back. Record how many extras there are, and how many sit
   at a second shared with another comment or at the window's start.
4. Fetch the same window again with the limit set to `100` instead of `auto`. The two id sets are
   **identical**.
5. Kill a third run with Ctrl-C and resume it. It gives the identical set again, with no
   duplicate lines.
6. 20 random shared records are equal field by field to the reference.
- **Done:** 2–6 come out clean. Record the extras count in the collection log entry. It is the
  measured size of the browser tool's loss.

### Step 9 — The cleaning core (2.0 h)
Write the tests first, from hand-built raw records.
- `hash_author`: 16 lowercase hex characters, deterministic, depends on the key, `None` → `None`,
  handles non-ASCII, and one **pinned vector** (computed once in a REPL with a test key, then
  hard-coded).
- `split_edited`: `False` → `(False, None)`; `1473600000` → `(True, 1473600000)`; a float →
  truncated to an int; `True` → `(True, None)`.
- `clean_comment` / `clean_post`: the output has exactly the schema's columns; every kept field
  passes through unchanged; `author` is hashed; timestamps are UTC.
- **Every "dropped, checked" rule fails when broken:** `name` ≠ `t1_`+id, a `permalink` that doesn't
  match, `ups ≠ score`, `subreddit = "news"`, `archived = True`, `downs = 1`, and `is_self` that
  disagrees with `domain` each raise `RuleViolation`, and the message contains no body or author.
- **Schema drift:** an extra field and a missing required field each raise `SchemaDrift`. A post
  without `preview` or `post_hint` cleans normally.
- A real record from each raw file, run through the cleaner, gives a row that
  `pa.Table.from_pylist([row], schema=...)` accepts.
- **Done:** all of these pass.

### Step 10 — Parquet, verification, and the pipeline (1.5 h)
- `write_parquet` plus `verify_parquet` on a fixture of a few thousand rows passes. Each of these
  fails `verify_parquet`: a changed body, a missing row, two rows swapped, and a null where the
  raw has a value.
- `run` on a fixture chunk against `FakeArctic`, with a crash injected after the `.tmp` is
  written: the resume rebuilds it, and the final file is correct. `run` on a finished chunk does
  nothing.
- Reading the corpus folder with `pd.read_parquet` gives a `subreddit` column equal to
  `"politics"`, and `created_utc` has dtype `datetime64[s, UTC]`.
- **Measure the compression level and page size (D11)** on the match-test window. Write it at levels 10
  and 19, each with the default page size (1 MB) and with `data_page_size=8 MB`, and record the
  size and write time of each. Choose. It becomes a log entry. The 2026-09-29 benchmark on 300k
  comments suggests level 19 with 8 MB pages: about 7% smaller than level 10, and about 1 extra
  minute of write time per month. Also compare the default row-group size (one group per
  file at this volume) with `row_group_size=250_000`. Smaller groups let a date filter skip parts
  of a month, and cost about 4% in size (1M rows: 76.3 MB with one group, 79.5 MB with groups of
  100k). Streaming memory is set by `batch_size`, not by the row-group size (about 120–140 MB
  either way, measured).
- **Done:** these pass, and the level is chosen.

### Step 11 — Real runs (0.5 h active)
- **Daytime:** `run posts-2016-09` through `posts-2016-12` (small; the whole posts pull took about 18
  minutes with the browser). Check that each month's provenance file has zero rule violations
  and a row count equal to the raw count.
- **Night 1:** `run comments-2016-11` and `run comments-2016-09`, in two terminals, each under
  `caffeinate -i`.
- **Night 2:** `run comments-2016-10` and `run comments-2016-12`.
- **Each morning:** read the log tails and the provenance files. A chunk that stopped on
  `TooManyFailures` is simply run again. A chunk that stopped on `RuleViolation` or
  `SchemaDrift` is **not** run again: see the decision rules.
- **Done:** all eight checkpoints say `done`, and eight Parquet files are in the corpus.

### Step 12 — Checks across months, old files, manifest (0.75 h)
- Plot daily comment and post counts across all four months. Look for cliffs, especially at the
  month joins. The election is the expected peak.
- Across the whole corpus: no duplicate `id` in comments or in posts, and every `created_utc` falls
  in [2016-09-01, 2017-01-01).
- Compare the counts against the browser-tool files for the same days: the script's total should
  be slightly **higher**, in line with the Step 8 extras rate.
- **Then delete by hand:** the three browser-tool `.jsonl` files and
  `data/raw/r_politics_posts.parquet`. First record their sha256s in the manifest as superseded.
  They hold usernames and are now replaced.
- **`MANIFEST.md`**: the endpoints and parameters, the bounds of each chunk, the fetch dates,
  the raw sha256 and the Parquet sha256 of each chunk, row counts, the rule tables (or a pointer
  to the log entry), the hash scheme (never the key), the pyarrow version and zstd level, whether
  the step-down fired, the Step 8 result, and `subreddit_id = t5_2cneq`. No usernames.
- **Done:** the checks are clean, the manifest exists, and `data/raw/` holds no Arctic Shift
  files.

---

## Decisions

| # | Decision | Decided 2026-09-29 |
|---|---|---|
| D1 | User-Agent | `partisan-persistence/0.1 (research; <your GitHub profile URL>)` |
| D2 | `limit` | `auto`, dropping to `100` after repeated timeouts (D5) |
| D3 | Delay between requests | 1 s per process; no more than two processes |
| D4 | Retries | 8 failures in a row; backoff capped at 300 s |
| D5 | Failure counting | Every failure counts: 429, server timeout, 5xx, connection errors. A success resets the count. Two timeouts in a row → `limit=100` |
| D6 | Temp `.jsonl` format | `json.dumps(r, ensure_ascii=False, separators=(",", ":"))`. Temporary only |
| D7 | Dev dependencies | `dev` extra in `pyproject.toml` |
| D8 | Storage | Cleaned Parquet only (zstd), one file per kind per month, subreddit in the folder path. The raw `.jsonl` is temporary; its sha256 is kept |
| D9 | Author identifiers | HMAC-SHA256, 16 hex characters, applied during cleaning |
| D10 | Cleaning rules | The two tables above |
| D11 | zstd level, page size, row-group size | **Decided 2026-11-26:** level 19, 8 MB pages, 100k-row groups (`batch_rows`). Measured on the 2.1M-row Sep–Oct file: 154.5 MB, 94 s, 774 MB peak RAM; 12 options compared |

---

## Decision rules (for whoever runs this)

- **A probe contradicts the facts table:** `select_new` raises `BadPage`. Stop, repeat the probe,
  and ask James. Never loosen a check.
- **The match test finds a reference id the script lacks:** a script bug. Don't run overnight.
  Bring the id, its timestamp, and whether its second was at a page break.
- **`RuleViolation` or `SchemaDrift` in a real run:** the temp `.jsonl` is still there, so nothing
  is lost. Stop and bring the field, the id, and the check to James. The fix is a **new rule**, and
  a new rule is a log entry. Never edit a check to make it pass, and never let it skip the row.
- **`StuckSecond`:** stop and ask. If the limit had already dropped to 100, the first thing to try
  is running it again, since it restarts at `auto`.
- **`BadResponse`:** stop, copy the body from the log, and ask.
- **Frequent 429s or timeouts:** increase D3, or run one chunk at a time.
- **The temp `.jsonl` is deleted only by `run`,** and only once `verify_parquet` has passed.
  Nothing else deletes it.
- **Out of scope:** row filtering of any kind (bots, deleted bodies, snopes), masking usernames
  inside bodies (PENDING), keyword search, `/comments/tree` and `/comments/ids`, other subreddits
  or years, and database ingestion.

---

## Effect on week-03

- Block 1 is replaced by this plan: about 11 h against the 1.5 h budgeted. Week-03 goes from
  12.5 h to about 22 h, so R1 spans two weeks. Block 2 (the reading) fits into the download
  nights. Block 3.1 (the link matcher and its tests) can be built meanwhile against the old
  Sep–Oct file.
- Block 3's `iter_jsonl` over raw files is no longer needed. Block 3 reads Parquet:
  `pd.read_parquet(..., columns=["id", "body", "parent_id", "link_id", "created_utc"])`.
- Block 4's `is_recoverable` has to test `author_hash == hash_author("[deleted]")` rather than
  the literal string.
- Block 6 says the text sent to a third-party API "has no usernames". Bodies can contain
  `/u/name` mentions. See the 2026-09-29 PENDING entry.
- Re-cut week-03's budget table once the log entries are reviewed.
