# START HERE

The map of this project. Read this first, then `direction.md`, then the open questions below.

Written 2026-09-14, during the gap between the August reassessment and the Winter Term proposal.
**The decided/open ledger below was derived by reading the repo, not dictated — if a line is
wrong, fix it here and log the correction.**

One rule that keeps this file honest: **every "decided" line cites a dated entry in
`decisions-log.md`, and every "open" line names what would settle it.** This file is an index,
never a second source of truth. `CLAUDE.md` went stale in exactly the way that happens when a
summary starts holding facts of its own.

---

## Status in five lines

1. Last commit was **2026-07-27**. There is no working pipeline — `db/schema.sql`, `db.py`,
   `hashing.py`, and both test files are 0-byte placeholders and `research.db` has no tables.
2. Everything since July has been **documentation**: the reading list, the question criteria, the
   prior-work scans, and `direction.md`.
3. The **X / Community Notes design was left in August**. The project now proposes Reddit public
   archives and snope-function classification. See `direction.md`.
4. That new direction is **PROPOSED, not decided.** Nothing has ratified it.
5. The next hard date is **October 1, 2026** — the Winter Term independent proposal deadline.

---

## DECIDED

Standing decisions. Each one has a dated entry in `decisions-log.md`; that log outranks this file
and every spec.

| Decision | Logged |
|---|---|
| Reddit's **Data API** is closed to this project — the researcher program needs institutional affiliation | 2026-07-26 |
| Bluesky, Mastodon, and YouTube surveyed and **rejected** as venues | 2026-07-26 |
| Telegram **deferred**, triggered by a milestone (X-leg analysis complete), not a date | 2026-07-26 |
| Community Notes is a **viable data source** — the audit answered yes, over 2.9M notes | 2026-07-27 |
| Author identifiers **hashed at ingestion**; usernames never stored | spec, hard rule 4 |
| The pipeline is **transparently biased**, never claimed unbiased | spec, hard rule 5 |
| **Validation gate**: no analysis until ≥90% precision on 300+ hand-labeled items, then config freezes | spec, hard rule 1 |
| **No ToS-violating collection, ever** | spec, hard rule 3 |
| Fine-tune existing open models; **never train from scratch** | spec |

### Decided, then superseded in practice

| Decision | Logged | What happened |
|---|---|---|
| X-primary claim-linked design adopted; treated vs. control on note publication | 2026-07-26 | Left during the August reassessment. Spec v2 is in `archive/`. |

---

## OPEN

Nothing below is settled. Each line names what would settle it.

### Blocking the October 1 proposal

1. **Is the snope direction the project?**
   `direction.md` says PROPOSED, not decided, and no log entry ratifies or rejects it.
   *Settled by:* R1, the five-hour de-risking pilot, plus a dated log entry.

2. **Do Ruths and Margolin have the 2,125 labels, and will they share?**
   Branches the annotation load between roughly 2 hours and 20 hours.
   *Settled by:* an email, still unsent. Academics answer on a timescale of weeks, so this is the
   single most time-sensitive item in the repo.

3. **Are Arctic Shift / Pushshift-derived archives acceptable under hard rule 3?**
   Leaning yes — four 2025–26 papers cite Arctic Shift and there is a standard citation form. But
   Reddit requested removal of the Pushshift archive from Academic Torrents in July 2026, and
   precedent is not permission.
   *Settled by:* a judgment call written up as a log entry, either way. Also a decay risk: start
   the download regardless, because it can only get worse.

4. **Has part (a) already been done?**
   *PNAS Nexus* 2(3): pgad018 (2023) collected all-Reddit fact-check links 2016–2018 and is still
   unread. It is load-bearing for any claim about scale.
   *Settled by:* about two hours of reading.

### Blocking Winter Term (must be answered before January 5)

5. **Corpus scope — a bounded community set, or all of Reddit 2005–2025?**
   The obstacle is data volume, not code. Full Reddit comment history runs to multiple terabytes
   compressed; Arctic Shift per-subreddit extracts are the version that fits one laptop.
   *Settled by:* a scope decision and a log entry. Walking into a three-week term with this open
   means spending the first days on downloads instead of modeling.

6. **Primary contribution — instrument or finding?**
   `direction.md` states instrument-primary, and `research-question-criteria.md` says explicitly
   that this is a decision to log rather than inherit. It has not been logged.
   *Settled by:* a log entry.

### Open, not urgent

7. **Target venue for the paper.** Affects framing more than content.

### Carried from the X era — moot unless X returns

Preserved because they were real findings, not because they are current.

- 210,708 Community Notes (7.2%) with no `NoteStatusHistory` row. Identical across two runs, so
  not a download artifact.
- The two \$5 X API access tests, never run.
- Whether the validation gate applies once or per-platform.
- Selection criteria for which unpublished-note posts enter the control pool.

---

## Where everything lives

**Current:**

| File | What it is |
|---|---|
| `START-HERE.md` | this file — the map and the decided/open ledger |
| `direction.md` | the proposed direction: snope-function classification. **PROPOSED, not decided** |
| `decisions-log.md` | dated entries. **Outranks this file, the specs, and the plans** |
| `research-question-criteria.md` | the standard a candidate question must meet |
| `reading-list.md` | tiered annotated bibliography with per-entry citation confidence |
| `prior-work/` | literature scans against specific candidates |
| `plans/` | per-period implementation plans, `week-NN-*.md`. Now tracked in git |

**Archived** — see `archive/README.md` for why each file is there. Nothing in `archive/` should be
planned from.

**Not in this repo:** the data-science roadmap artifact (rev. 3, 2026-08-20), which carries the
lettered work items — A1–A5 for the Alumni app, **R1–R4 for this project**, F and D for
foundations and deferred work. R1 is the pilot, R2 corpus reconstruction, R3 the classifier, R4
the inductive typology. R2 and R3 implement part (a) of `direction.md`; R4 implements part (b).

---

## Hard rules, unchanged

The full list lives in the spec and is restated in `CLAUDE.md`. Two worth repeating here because
they have already been violated or nearly so:

- **Every editorial or modeling choice gets a dated log entry the day it is made.** First person
  where the entry is about James. A choice not yet made is logged `PENDING` and marked NOT
  DECIDED, never backfilled to look settled. The August reassessment went unlogged for seven
  weeks, which is why this file had to be written.
- **Collect before building.** Data not collected now may be uncollectable later. This is the
  rule the Arctic Shift download answers to.
