# Brief: plan the Arctic Shift fetch script (R1)

*Written 2026-09-29 for a planning agent. Scope: bulk download only.*

## Your role

Help James **plan** a Python script that downloads the rest of the R1 data from the Arctic Shift
API without anyone watching a browser. **James writes the code.** You do not write the script. Act
as a mentor: lay out the design, the decisions he has to make, and the tests, then critique his
code when he brings it back. Ask clarifying questions before committing to a plan. Give options
with tradeoffs, then a recommendation.

**What you hand back:** a step-by-step plan James can approve. It should cover the functions and
what each one does, the order to build them in, the tests for each piece, a time estimate per
step, and a list of the decisions only James can make. Keep it to what this brief covers.

## Read first

1. `CLAUDE.md`: hard rules. Rules 3 (scope), 4 (privacy), 6 (timestamps), 7 (backups), and 8
   (collect early) all apply here.
2. `docs/START-HERE.md`
3. `docs/decisions-log.md`, especially these 2026-09-27 entries: "Arctic Shift public archives
   approved", "Snope-function direction adopted with R1 kill criteria", and "PENDING: Usernames
   in raw Arctic Shift files".
4. `docs/plans/week-03-r1-pilot.md`, Blocks 1 and 3. This script replaces the browser download in
   Block 1. Its output feeds Block 3.

## Why a script

- The Arctic Shift browser download tool took about 4.5 h per month of r/politics comments
  (2,107,074 comments, 1.34 GB, for 2016-09-11 → 2016-10-10), and it has to be watched the whole
  time.
- Keyword search (`/api/comments/search?subreddit=politics&body=snopes`) **times out**. The docs
  say keyword search is not supported for very active subreddits. Do not plan around it.
- `/api/comments/tree` works one post at a time (about 158k posts in the window). That means more
  requests than paging through comments in time order, not fewer. Not useful for bulk.
- A script gets the same data at about the same speed. What it adds is that it runs unattended
  overnight and can resume after a failure.

## What is already on disk (`data/raw/`)

| File | Covers (UTC, `created_utc`) | Records |
|---|---|---|
| `r_politics_posts.jsonl` | 2016-09-01 00:00:04 → 2016-12-30 23:53:08 | 158,816 |
| `r_politics_comments.jsonl` | 2016-09-01 00:00:01 → 2016-09-11 01:10:53 | (count it) |
| `r_politics_comments-sep-oct.jsonl` | 2016-09-11 00:00:03 → 2016-10-10 23:59:59 | 2,107,074 |

The two comment files overlap on 2016-09-11 00:00–01:10, so de-duplicate on `id` when reading.
The browser tool treated the end date as exclusive, which is how 2016-12-31 went missing from the
posts file.

Comment fields as returned: `author`, `author_flair_css_class`, `author_flair_text`, `body`,
`controversiality`, `created_utc` (int epoch seconds), `distinguished`, `edited`, `gilded`, `id`,
`link_id`, `name`, `parent_id`, `permalink`, `retrieved_on`, `score`, `stickied`, `subreddit`,
`subreddit_id`, `ups`.

## What the script must fetch

| Target | From (inclusive, UTC) | To (exclusive, UTC) |
|---|---|---|
| r/politics comments | 2016-10-11 00:00:00 | 2017-01-01 00:00:00 |
| r/politics posts | 2016-12-31 00:00:00 | 2017-01-01 00:00:00 |

Split into chunks: Oct 11–31, November, December, and the Dec 31 posts. At most **two chunks
running at once.** Arctic Shift is run by one volunteer.

## API facts (verify against the README before relying on them)

Source: `github.com/ArthurHeitmann/arctic_shift/blob/master/api/README.md`

- Base: `https://arctic-shift.photon-reddit.com/api/`
- `comments/search` and `posts/search` take `subreddit`, `after`, `before`, `limit`, `sort`, and
  `fields`.
- Rate limiting changes with server load. A 429 response carries `X-RateLimit-Reset` (seconds) or
  `X-RateLimit-Reset-At` (a timestamp).
- **To check in the README:** the maximum `limit`; whether `after` and `before` are inclusive or
  exclusive; the accepted formats (epoch vs. date string); the `sort` values; and the response
  shape (e.g. whether results are under `data`).
- `requests` is already a project dependency. `zstandard` is not. The `zstd` CLI is available for
  compression.

## Requirements

1. **Resumable.** Save a checkpoint (last `created_utc` plus the ids already seen at that
   timestamp) after every page. A crash or restart continues from the checkpoint and never starts
   over.
2. **Append as you go.** Write each page to disk when it arrives. Never hold a whole chunk in
   memory.
3. **Timestamp ties, the main thing to get right.** Many comments share the same second. If a page
   ends partway through a second and the next request starts with `after=` that second, comments
   can be skipped or repeated. The plan must say how the script avoids losing any, e.g. overlap
   by one second and de-duplicate on `id`. This fails silently (hard rule 6).
4. **Explicit UTC boundaries.** Use epoch seconds. Inclusive start, exclusive end, as written in
   the table above. Filter only on `created_utc`, never `retrieved_on` or `edited`.
5. **Errors.** Back off on 429 using the reset header. Retry timeouts and 5xx errors with capped
   exponential backoff. After N failures in a row, stop cleanly with a clear message rather than
   looping forever.
6. **Raw means raw.** Save records exactly as returned, all fields. Filtering and cleaning happen
   later in Block 3, in separate files.
7. **Log to a file** (page count, records, current timestamp, retries) so an overnight run can be
   checked in the morning.
8. **Unattended.** It must run under `caffeinate -i python3 …` on macOS with nobody watching.

## How to know the output is complete

There is no official count to check against, so the plan needs its own checks:

- **Match an existing file first.** Before any overnight run, fetch a window that is already on
  disk (e.g. 2016-10-01 → 2016-10-02) and compare the sets of `id`s exactly against
  `r_politics_comments-sep-oct.jsonl`. They must be identical. This is the main test.
- Every line parses as JSON. No duplicate `id`s after de-duplication.
- The min and max `created_utc` of each chunk fall inside its bounds.
- Comments per hour or day have no unexplained gaps or cliffs.

## After download (in the plan, not the script)

- Record SHA-256 of each `.jsonl`, compress with `zstd -10 -T0`, check with `zstd -t`, then
  delete the uncompressed copy.
- Add to `MANIFEST.md` (week-03 plan, Block 1.3): endpoint, parameters, download dates, record
  counts, checksums. No usernames.

## Constraints

- **Usernames.** Raw records carry `author` fields. How to handle them is PENDING in the decisions
  log. Until James decides, raw files stay local only. No backups, no commits, no sharing (`data/`
  is gitignored). If James picks the "hash before storing" option before running, author hashing
  moves into this script, and the plan must change to match.
- **Scope.** Only the R1 window above. Corpus scope beyond R1 is an open decision. Do not plan for
  scaling up, other subreddits, or other years.
- **Out of scope for this brief:** finding the Snopes links, fetching parents (`/comments/ids`) or
  replies (`/comments/tree`), database ingestion, and analysis.
- **Decisions log.** Switching from the browser tool to a script is a method choice. Remind James
  it needs a dated entry (`## YYYY-MM-DD — Title`, then **Decision:** / **Alternatives
  considered:** / **Consequences:**, first person where it is about him).

## Open questions for James

1. Where should the script live: `scripts/fetch_arctic.py`, or a module in `src/pp/`
   (`src/pp/arctic.py` is already planned for reading)?
2. Output location: straight into `data/raw/arctic_shift/r_politics/2016-09-01_2016-12-31/`
   (the Block 1.3 layout), or a staging folder first?
3. Does the username decision happen before or after the run?
4. What User-Agent string should the script send (project name, and whether to add contact
   details)?
