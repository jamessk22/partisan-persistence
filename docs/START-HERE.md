# START HERE

The map of this project. Read this first, then `direction.md`, then `decisions-log.md`.

Written 2026-09-14. Last updated 2026-09-27 (Arctic Shift approved; direction adopted; R1 active).

**Two rules keep this file honest.** Every "decided" line cites a dated entry in
`decisions-log.md`, and every "open" line names what would settle it. This file is an index,
never a second source of truth. If a line here disagrees with the log, the log is right: fix the
line and log the correction.

---

## Status in five lines

1. **No working pipeline.** Last code commit was 2026-07-27. `db/schema.sql`, `db.py`,
   `hashing.py`, and both test files are 0-byte placeholders; `research.db` has no tables.
2. **The direction is adopted** (2026-09-27): classifying snope *function* on Reddit public
   archives, instrument-primary, with **R1 kill criteria** written into the log entry. The X /
   Community Notes design is the named fallback.
3. **Arctic Shift is approved** (2026-09-27). The first extract (r/politics, Sept–Dec 2016) was
   downloaded the same day. It appears to be missing 2016-12-31, and it contains usernames (see
   open items).
4. **Active work: R1**, the de-risking pilot. Draft plan in `plans/week-03-r1-pilot.md`,
   waiting for confirmation.
5. **Next hard date: October 1, 2026**, the Winter Term independent proposal deadline.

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

### Standing rules — not in the log

These come from `CLAUDE.md` and the archived spec. They are treated as binding but have no dated
log entry, so they fail this file's own rule until one is written.

| Rule | Source |
|---|---|
| Author identifiers **hashed at ingestion**; usernames never stored | `CLAUDE.md` hard rule 4 |
| The pipeline is **transparently biased**, never claimed unbiased | `CLAUDE.md` hard rule 5 |
| **Validation gate**: no analysis until ≥90% precision on 300+ hand-labeled items, then config freezes | `CLAUDE.md` hard rule 1 |
| **No ToS-violating collection, ever** | `CLAUDE.md` hard rule 3 |
| Fine-tune existing open models; **never train from scratch** | `CLAUDE.md`, Stack |

---

## OPEN

Nothing below is settled. Each line names what would settle it.

### Blocking R1 or R2

1. **Usernames in the raw Arctic Shift files.** Hard rule 4 says usernames are never stored; the
   files store them, and hard rule 7 wants them backed up. Logged PENDING 2026-09-27 with three
   options. *Settled by:* a log entry, **before the first backup of those files** and before R2
   ingestion.

2. **The missing 2016-12-31.** The posts file ends at 2016-12-30 23:53:08 UTC; the end date was
   probably exclusive. Parekh's window is Sept–Dec 2016. *Settled by:* pulling that day again and
   checking the comments file the same way (hard rule 6).

3. **Do Ruths and Margolin have the 2,125 labels, and will they share?**
   Branches the annotation load between roughly 2 hours and 20 hours. R1 does not wait on it.
   *Settled by:* their reply. **Email sent 2026-09-25** to derek.ruths@mcgill.ca and
   dm658@cornell.edu, asking for the labeled pairs (IDs plus labels) and for feedback on automating
   the typology, and asking them to forward it to Deven Parekh if he holds the data (no current
   address for him was found). **If there is no reply by 2026-10-09**, follow up with Ruths alone,
   then Margolin separately.

4. **Has part (a) already been done?** Two papers are unread and load-bearing. This is now **R1
   kill criterion 4**:
   - *PNAS Nexus* 2(3): pgad018 (2023) — all-Reddit fact-check links 2016–2018. Load-bearing for
     any claim about scale.
   - arXiv:2601.17601, "Why They Link" (Jan 2026) — a hyperlink-intent taxonomy. If it already
     classifies fact-check-citation intent well, part (a)'s shape changes.
   *Settled by:* about three hours of reading, scheduled in the R1 plan.

### Blocking Winter Term (must be answered before January 5)

5. **Corpus scope — a bounded community set, or all of Reddit 2005–2025?**
   The obstacle is data volume, not code. Full Reddit comment history runs to multiple terabytes
   compressed; Arctic Shift per-subreddit extracts are the version that fits one laptop.
   *Settled by:* a scope decision and a log entry.

6. **The stack.** The spec's spaCy + mpnet/FAISS + DeBERTa-NLI stack was built for claim
   *matching*. The adopted direction needs text *classification*.
   *Settled by:* a log entry once R1 shows what the task needs.

### Open, not urgent

7. **Target venue for the paper.** Affects framing more than content. Instrument-primary
   (2026-09-27) points toward ML / NLP venues that take applied instruments.

### Gaps in the log

Choices that were made or assumed but never logged. Each needs an entry the day it is actually
decided, not a backfill.

- **Author-hashing scheme.** Salted HMAC-SHA256 appears only as the example entry in the archived
  week-01 plan. `AUTHOR_HASH_SALT` exists in `.env`; `hashing.py` is empty.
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

- **Hard rule 7 is unmet.** `data/backups/` is empty. The 2.2 GB Community Notes snapshot at
  `data/raw/community_notes/2026-07-26/` is gitignored and exists as one copy on one machine. The
  Arctic Shift files are in the same position, but should not be backed up until open item 1 is
  settled.
- **The Arctic Shift files are not in a dated folder.** They sit at `data/raw/r_politics_*.jsonl`,
  unlike `community_notes/2026-07-26/`. Worth moving into a dated, source-named folder once the
  comments download finishes.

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
| `plans/` | implementation plans. **R1 is active**; the X-era plans are in `archive/plans/` |
| `archive/` | superseded designs, plans, and the Community Notes audit. **Do not plan from it.** Its README maps old paths to new |

**Not in this repo:** the data-science roadmap artifact (rev. 3, 2026-08-20), which carries the
lettered work items — A1–A5 for the Alumni app, **R1–R4 for this project**, F and D for
foundations and deferred work. R1 is the pilot, R2 corpus reconstruction, R3 the classifier, R4
the inductive typology. R2 and R3 implement part (a) of `direction.md`; R4 implements part (b).

---

## Two hard rules worth repeating

The full list is in `CLAUDE.md`. These two have already been broken or nearly so.

- **Every editorial or modeling choice gets a dated log entry the day it is made.** First person
  where the entry is about James. A choice not yet made is logged `PENDING` and marked NOT
  DECIDED, never backfilled. The August reassessment went unlogged for seven weeks, and the
  archive question was described as undecided for two months after it had been decided.
- **Collect before building.** Data not collected now may be uncollectable later. The first
  Arctic Shift pull started 2026-09-27. Further pulls wait on the corpus-scope decision.
