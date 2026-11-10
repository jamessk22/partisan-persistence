# START HERE

The map of this project. Read this first, then `direction.md`, then `decisions-log.md`.

Written 2026-09-14. Last updated 2026-10-13 (synced to the 2026-09-29 entries; Winter Term no
longer a dedicated build block; hours budget added).

**Two rules keep this file honest.** Every "decided" line cites a dated entry in
`decisions-log.md`, and every "open" line names what would settle it. This file is an index,
never a second source of truth. If a line here disagrees with the log, the log is right: fix the
line and log the correction.

---

## Status in five lines

1. **No working pipeline.** Last code commit was 2026-07-27. `db/schema.sql`, `db.py`,
   `hashing.py`, and both test files are 0-byte placeholders; `research.db` has no tables. The
   fetch-and-clean code in `plans/r1-arctic-fetch.md` has not been started.
2. **The direction is adopted** (2026-09-27): classifying snope *function* on Reddit public
   archives, instrument-primary, with **R1 kill criteria** written into the log entry. The X /
   Community Notes design is the named fallback.
3. **The browser downloads are being replaced** (2026-09-29). They silently drop records, so all
   four months of r/politics Sept–Dec 2016 are re-fetched with an API script that stores only a
   cleaned, author-hashed Parquet corpus. The three browser-tool files in `data/raw/` are kept
   only as the reference for the match test, then deleted.
4. **Active work: R1.** First `plans/r1-arctic-fetch.md` (about 11 h, confirmed 2026-09-29), then
   Blocks 2–7 of `plans/week-03-r1-pilot.md` (about 11 h, still a draft). At the term-time pace
   below, the R1 verdict lands around late November.
5. **No hard dates.** The Winter Term independent course was not taken (see Time budget), and the
   roadmap's other project was shelved, so this is now the main project. The soft target is
   Feb–Mar 2027 or about May 2027; the roadmap lays out both.

## Time budget

James's estimates, stated 2026-10-13. Not a log decision; it is scheduling, not an editorial or
modeling choice.

| Period | Hours per week | About |
|---|---|---|
| School term, now → Dec 18 | 4–5 | 40–45 h |
| Winter break, Dec 19 → Jan 4 | ~25 (more if needed) | 60 h |
| Winter Term, Jan 5 → 23 | ~35 in evenings; ~0 in the Anguilla week | 70 h |
| Spring term, Jan 24 → | 4–5 | 40–45 h to end of March |

**Winter Term is not a dedicated build block.** James was told the independent course was
available but chose another Winter Term class. Winter Term classes carry no homework and the
afternoon activity is lighter, so evenings are still the largest block of project time in the
year. The daytime is not.

---

## DECIDED

### Logged decisions

| Decision | Log entry |
|---|---|
| Reddit's **Data API** is closed to this project — the researcher program needs institutional affiliation | 2026-07-26 |
| Bluesky, Mastodon, and YouTube **rejected** as venues | 2026-07-26 |
| Telegram **deferred**, triggered by a milestone of the X leg — moot while X is only the fallback | 2026-07-26, 2026-09-27 |
| Community Notes is a **viable data source** — the audit answered yes, over 2.9M notes | 2026-07-26 (X-primary entry, audit findings) |
| X-primary claim-linked design — **superseded as the plan, kept as the named fallback** | 2026-07-26, 2026-09-27 |
| **Arctic Shift public archives approved**, superseding the July rejection | 2026-09-27 |
| **Snope-function direction adopted**, with R1 kill criteria | 2026-09-27 |
| Primary contribution is the **instrument**, not a finding | 2026-09-27 |
| R1 collection by **API script**; all four months re-fetched (browser tool drops records) | 2026-09-29 *(not yet reviewed by James)* |
| Author identifiers **pseudonymized**: HMAC-SHA256, first 16 hex characters | 2026-09-29 *(not yet reviewed by James)* |
| Only a **cleaned Parquet corpus** is stored; raw pulls are temporary. Resolves the raw-file username question | 2026-09-29 *(not yet reviewed by James)* |

### Standing rules — not in the log

These come from `CLAUDE.md` and the archived spec. They are treated as binding but have no dated
log entry, so they fail this file's own rule until one is written.

| Rule | Source |
|---|---|
| Author identifiers **hashed at ingestion**; usernames never stored. The scheme is now logged (2026-09-29); the rule itself is PENDING for usernames inside text (open item 1) | `CLAUDE.md` hard rule 4 |
| The pipeline is **transparently biased**, never claimed unbiased | `CLAUDE.md` hard rule 5 |
| **Validation gate**: no analysis until ≥90% precision on 300+ hand-labeled items, then config freezes. **Under revision**: PENDING 2026-09-28 (open item 5) | `CLAUDE.md` hard rule 1 |
| **No ToS-violating collection, ever** | `CLAUDE.md` hard rule 3 |
| Fine-tune existing open models; **never train from scratch** | `CLAUDE.md`, Stack |

---

## OPEN

Nothing below is settled. Each line names what would settle it.

### Blocking R1

1. **Usernames inside comment and post text.** The corpus hashes `author` but keeps `body`,
   `title`, and `selftext` as written, so hard rule 4 can't be met as worded. Logged PENDING
   2026-09-29 with three options. *Settled by:* a log entry **before Step 11 of
   `r1-arctic-fetch.md`** (the real runs), because masking `/u/name` would change the cleaning
   rules, which are permanent once the raw data is deleted. Also gates the first corpus backup.

2. **Review of the four 2026-09-29 entries.** All are marked "not yet reviewed by James", and
   `r1-arctic-fetch.md` Step 0 requires the review before any code runs. *Settled by:* James
   reading and correcting them, then changing each review line.

3. **Has part (a) already been done?** R1 kill criterion 4.
   - A broader scan on 2026-10-13 (`prior-work/scan-2026-10-13.md`) found **no direct
     competitor**. Claude did the searching and reading; James has not read the sources yet.
   - Still unread and load-bearing: *PNAS Nexus* 2(3): pgad018 (2023), all-Reddit fact-check
     links 2016–2018; and arXiv:2601.17601, "Why They Link" (Jan 2026), a hyperlink-intent
     taxonomy.
   *Settled by:* week-03 Block 2 (about three hours of reading).

### Blocking R2 or R3

4. **Do Ruths and Margolin have the 2,125 labels, and will they share?** Branches the annotation
   load between roughly 2 hours and 20 hours. R1 does not wait on it. Email sent 2026-09-25 to
   derek.ruths@mcgill.ca and dm658@cornell.edu; **follow-up sent; no reply as of 2026-10-13.**
   *Settled by:* their reply, or a decision to annotate without them before R3.

5. **Hard rule 1, rewritten for classification.** Logged PENDING 2026-09-28: a model–human κ
   gate plus a precision/recall floor on the Correction class. The three numbers, and whether the
   evaluation set is double-coded, are blank. *Settled by:* a DECIDED entry **before R3 runs**.

6. **Corpus scope: a bounded community set, or all of Reddit 2005–2025?**
   The obstacle is data volume, not code. Full Reddit comment history runs to multiple terabytes
   compressed; Arctic Shift per-subreddit extracts are the version that fits one laptop.
   *Settled by:* a scope decision and a log entry, before R2 starts (about late November).

7. **The stack.** The spec's spaCy + mpnet/FAISS + DeBERTa-NLI stack was built for claim
   *matching*. The adopted direction needs text *classification*.
   *Settled by:* a log entry once R1 shows what the task needs.

### Open, not urgent

8. **Target venue for the paper.** Affects framing more than content. Instrument-primary
   (2026-09-27) points toward ML / NLP venues that take applied instruments.

9. **Which soft deadline.** Feb–Mar 2027 or about May 2027; the roadmap compares them. *Settled
   by:* James's choice, best made at the R1 verdict, when R1's real hours are known.

### Gaps in the log

Choices that were made or assumed but never logged. Each needs an entry the day it is actually
decided, not a backfill.

- ~~**Author-hashing scheme.**~~ Logged 2026-09-29 (HMAC-SHA256, 16 hex characters); closes once
  James has reviewed that entry.
- **ML/DS over computational social science.** Stated by James in August; recorded only in
  `direction.md` and `reading-list.md`. On 2026-09-27 James put it as "the ML side of
  computational social science" (quoted in the direction entry). That is close to the August
  wording but not the same, so it still needs its own entry.
- **The standing rules above.**

### Carried from the X era — moot unless the X fallback is used

- 210,708 Community Notes (7.2%) with no `NoteStatusHistory` row. Identical across two runs, so
  not a download artifact.
- The two \$5 X API access tests, never run.
- Whether the validation gate applies once or per-platform.
- Selection criteria for which unpublished-note posts enter the control pool.

---

## Known risks outside the docs

- **Hard rule 7 is unmet.** `data/backups/` doesn't exist. The 2.2 GB Community Notes snapshot at
  `data/raw/community_notes/2026-07-26/` is gitignored and exists as one copy on one machine. The
  Arctic Shift corpus can be backed up once it exists, subject to open item 1.
- **The hash key is permanent.** If `AUTHOR_HASH_SALT` is lost or changed, later pulls can't be
  linked to the corpus. `r1-arctic-fetch.md` Step 0 backs it up separately before the first run.
- **About 1.9 GB of browser-tool files** sit in `data/raw/`. They are deleted at Step 12 of the
  fetch plan, after the match test, not before.

---

## Where everything lives

| File | What it is |
|---|---|
| `START-HERE.md` | this file — the map and the decided/open ledger |
| `decisions-log.md` | dated entries, with an index at the top. **Outranks everything** |
| `direction.md` | the direction: snope-function classification. **ADOPTED 2026-09-27** |
| `research-question-criteria.md` | the standard a candidate question must meet |
| `reading-list.md` | tiered annotated bibliography with per-entry citation confidence |
| `prior-work/` | literature scans against specific candidates |
| `plans/` | implementation plans. **R1 is active**: `r1-arctic-fetch.md` (confirmed), then `week-03-r1-pilot.md` Blocks 2–7 (draft). X-era plans are in `archive/plans/` |
| `archive/` | superseded designs, plans, and the Community Notes audit. **Do not plan from it.** Its README maps old paths to new |

**Not in this repo:** the data-science roadmap artifact (rev. 5, 2026-10-13), which carries the
lettered work items — **R1–R4 for this project**, F and D for foundations and deferred work, and
A1–A5 for the Alumni app, now shelved. R1 is the pilot, R2 corpus reconstruction, R3 the classifier, R4
the inductive typology. R2 and R3 implement part (a) of `direction.md`; R4 implements part (b).

---

## Two hard rules worth repeating

The full list is in `CLAUDE.md`. These two have already been broken or nearly so.

- **Every editorial or modeling choice gets a dated log entry the day it is made.** First person
  where the entry is about James. A choice not yet made is logged `PENDING` and marked NOT
  DECIDED, never backfilled. The August reassessment went unlogged for seven weeks, and the
  archive question was described as undecided for two months after it had been decided.
- **Collect before building.** Data not collected now may be uncollectable later. The first
  Arctic Shift pull started 2026-09-27 and is being redone by script. Further pulls wait on the
  corpus-scope decision.
