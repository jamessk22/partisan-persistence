# CLAUDE.md — Partisan Persistence

Standing instructions for any AI session working in this folder.

## Read this first

**`docs/START-HERE.md`** — the map, plus the ledger of what is decided and what is open. Do not
plan anything from this file alone; it is deliberately short so it stays true.

Then **`docs/direction.md`** for the proposed direction, and **`docs/decisions-log.md`**, which
outranks every other document here including this one. A later log entry overrides any spec.

## What this project is

A personal research project (**not schoolwork**) by James Skowronek on how people use fact-checks
in online conversation. Long-term goal: a publishable paper and, beyond it, a transparent
consumer fact-checking tool.

**The direction is in flux and this matters more than anything else in this file.** The X /
Community Notes design was adopted in July 2026 and set aside in practice during an August
reassessment; the 2026-09-14 log entry formally holds it open pending R1. The
proposed replacement — automated classification of fact-check citation *function* on Reddit public
archives, built on Parekh, Margolin & Ruths (2020) — is written up in `docs/direction.md` and is
**PROPOSED, not decided**. Anything in `docs/archive/` describes a superseded design or plan; do
not plan from it.

## Current state

Scaffold only. Last commit 2026-07-27. `db/schema.sql`, `src/pp/db.py`, `src/pp/hashing.py`, and
both test files are 0-byte placeholders; `research.db` has no tables. There is **no active
implementation plan** — the two X-era plans are sealed in `docs/archive/plans/`. Detail lives in
`docs/START-HERE.md`; keep this section to a few sentences.

## Stack

Python end to end. Decided and not up for relitigation: fine-tune existing open models rather than
training from scratch, and keep everything above ingestion platform-agnostic so a second venue is
an adapter rather than a rewrite.

**Not settled under the current direction.** The spec's stack — spaCy extraction, mpnet + FAISS
retrieval, DeBERTa-v3 FEVER NLI verification — was designed for claim *matching*. The proposed
direction needs text *classification* (fine-tuned encoders on a six-category typology), which is a
different problem. Do not carry the old stack forward as though it were decided; see open question
6 in `START-HERE.md`.

## Hard rules — enforce these

1. **Validation gate.** No analysis until the instrument reaches ≥90% precision on a 300+
   hand-labeled evaluation set. Then the config freezes and analysis runs only on the frozen
   version. Do not let this be skipped or rushed.
2. **Decisions log.** Every editorial or modeling choice gets a dated entry the day it is made,
   in the format `## YYYY-MM-DD — Title` followed by **Decision:** / **Alternatives considered:** /
   **Consequences:**. **First person where the entry is about James** — "I have no institutional
   affiliation," not "the researcher has none." Third person for the project, the pipeline, and
   external actors. A choice not yet made is logged `PENDING` and explicitly marked NOT DECIDED,
   never backfilled to look settled. The log's honesty is what the auditability claim rests on.
3. **Hard scope.** No ToS-violating collection, ever, and no source whose terms prohibit research
   use. Reddit's *Data API* is closed to this project. Pushshift-derived public archives
   (Arctic Shift) were **rejected in the 2026-07-26 entry** and reopened as PENDING on 2026-09-25;
   until that entry is marked DECIDED, the rejection stands and nothing is collected from them. Bluesky, Mastodon, and YouTube are rejected — do not
   re-propose without new information. Telegram is deferred on a milestone trigger and is not
   scope. Push back hard on scope creep; this project has already lost one venue.
4. **Privacy.** Author identifiers hashed at ingestion; usernames never stored or needed.
5. **Framing.** The pipeline is *transparently biased*, not "unbiased." Claim auditability, never
   neutrality.
6. **Timestamps are load-bearing.** Whatever the venue, reading the wrong time column fails
   silently and invalidates everything downstream.
7. **Backups.** Dated copies of the database; raw collected data cannot be regenerated.
8. **Collect before building.** Data not collected now may be uncollectable later. Archive access
   is under active pressure, so once the archive question (rule 3) is settled, this rule points at
   starting the Arctic Shift download immediately.

## How to work with James here

This is a personal project, so full AI collaboration is welcome — unlike his schoolwork. The
`james-operating-manual` skill still governs everything else: ask clarifying questions before
open-ended tasks, plan and confirm before substantive work, push back on weak arguments, be
concise, give options with tradeoffs and then a recommendation.

**Act as a mentor.** Show James the path and critique what he builds, but the code and the results
should be his. The paper's prose is his own; AI organizes and critiques, and does not write
publishable prose.
