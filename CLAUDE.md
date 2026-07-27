# CLAUDE.md — Partisan Persistence (misinformation research)

Standing instructions for any AI session working in this folder. Read this first, then consult the files below as needed.

## What this project is

A personal research project (NOT schoolwork) by James Skowronek studying whether fact-checking affects the circulation of misinformation — and whether that depends on the structure of the space the claim is circulating in. Two components: (1) a transparent, auditable claim-matching pipeline (the instrument and open-source artifact), and (2) an analysis of claim circulation around corrections (the research contribution). Field: computational social science. Goal: publishable paper by March 2027; long-term, a consumer fact-checking tool.

**The venue design changed on 2026-07-26 and is now DECIDED.** Reddit is closed (policy, not technical). The adopted design is X-primary, claim-linked: X Community Notes identifies corrected posts for free, the X API is used only for targeted lookups, and the comparison is treated (note published) versus control (note written but never published). Telegram is a *deferred* possible second venue, not current scope. Spec v2 and the decisions log both reflect this.

## Key files

- `docs/decisions-log.md` — dated entries for every editorial and modeling choice. **A later entry overrides the spec.** Read this before planning or building anything. The 2026-07-26/27 entries carry the current design.
- `docs/community-notes-audit/community-notes-audit-results2.md` — **the corrected run (2026-07-27T03:44 UTC); use this one.** Measured over 2.9M notes: volume, publication lag, status tiers, repeat-noting. Read before proposing anything about the X leg. `...-results1.md` is the earlier run whose status-transition matrix was broken by a wrong column name; keep it, don't cite it.
- `docs/community-notes-audit/community-notes-audit.md` — what the audit did and how.
- **Two spec files exist. Read this before either.**
  - `docs/project-information/project-specs/partisan-persistence-project-spec-v2.md` — **the spec of record.** Adopted 2026-07-26. This is the file to plan from.
  - `docs/project-information/project-specs/partisan-persistence-project-spec.md` — v1, the pre-pivot original. Preserved unedited as the record of what was planned before Reddit closed. **Do not plan from v1.**
  - *For `weekly-plan-builder` and `project-status-sync`, which read "the spec in `docs/`": use v2.*
- `docs/project-information/project-context-summary.md` — condensed context: how the plan evolved and why.
- `README.md` — shareable general-audience description with a feedback-request section.
- `docs/implementation-plans/` — near-implementation-level plans, one per work period, named `week-NN-*.md` where NN counts from the project start (week 01 = July 24, 2026). The highest-numbered file is the plan of record.

## Active plan

**`docs/implementation-plans/week-02-x-leg-foundation.md`** (July 26 – Aug 2, 2026) — **confirmed plan of record; revised 2026-07-27 to 19.5 h** after the commit backlog and the audit re-run landed. Nine blocks: A config repair and placeholder cleanup, B the two $5 X API access tests, C the audit's remaining orphan caveat, D X-leg schema redesign, E author hashing, F **Community Notes ingestion — the block not to cut**, G backups, H tests, I close-out.

`week-01-foundation.md` is **sealed** (2026-07-26, closed early by the Reddit closure). Read it for the detail behind carryover blocks rather than expecting week-02 to repeat it.

## Current status

**As of July 27, 2026:** Phase 0. The repivot is complete, committed, and the corrected audit is in — but **the build is still at scaffold only**: `db/schema.sql`, `hashing.py`, `db.py`, and the tests are 0-byte placeholders and `research.db` has no tables. Next action: Block A of the active plan, because `config.py` still raises on import (Reddit vars, plus a `REDIT_USER_AGENT` typo) and everything downstream goes through it — then the two $5 X API access tests, then Community Notes ingestion. Collection outranks everything else.

Detailed status lives in the `partisan-persistence-status` memory file. Keep this section to a few sentences — it loads at the start of every session, so detail belongs there, not here. It is refreshed automatically by the `project-status-sync` skill on Wednesdays and Sundays at 11pm; Sunday also drafts the next period's plan via `weekly-plan-builder`.

## Stack (decided — don't relitigate)

Python end to end, one SQLite database (`research.db`). requests for fact-checks/Community Notes, spaCy for extraction v1, sentence-transformers (all-mpnet-base-v2) + FAISS for retrieval, DeBERTa-v3 FEVER NLI checkpoint for match verification, pandas for analysis. Fine-tune existing open models; never train from scratch. PRAW is out with Reddit. **Everything above ingestion must be written platform-agnostically** so a second venue is an adapter, not a rewrite — this is now a load-bearing constraint, not a preference.

## Hard rules (from the spec — enforce these)

1. **Validation gate:** No analysis runs until the matcher reaches ≥ 90% precision on a 300+ hand-labeled evaluation set. Then the pipeline config freezes; analysis runs only on the frozen version. Do not let this be skipped or rushed.
2. **Decisions log:** Every editorial or modeling choice (sources, thresholds, weightings, model swaps) gets a dated entry in the decisions log the day it's made. If a session makes such a choice, write the entry. Entries follow the Block 7.1 format (`## YYYY-MM-DD — Title`, then **Decision:** / **Alternatives considered:** / **Consequences:**). **Write in first person where the entry is about James** — "I have no institutional affiliation," not "the researcher has none." Third person for the project, the pipeline, and external actors; first person for his own choices, constraints, and judgment. A decision not yet made is logged as `PENDING` and explicitly marked NOT DECIDED, never backfilled to look settled — the log's honesty is what the auditability claim rests on.
3. **Hard scope:** The venue is **X**. Telegram is a *deferred* possible second venue — until that entry is written it is **not scope**, and no work gets scheduled against it. The decision is triggered by a milestone, not a date: assess at Phase 4 exit, when the X-leg analysis is done and no further data-science work on it is planned. Do not raise it earlier, and do not let it lapse unwritten when the trigger fires. Reddit is closed. Bluesky, Mastodon, and YouTube are surveyed and rejected — do not re-propose them without new information. Unconditional: no ToS-violating collection, ever, and no source whose terms prohibit research use. Fact-check sources remain ClaimReview plus X Community Notes. Push back hard on scope creep; this project has already lost a venue and cannot afford to chase another.
4. **Privacy:** Author identifiers hashed at ingestion; usernames never stored or needed.
5. **Framing:** The pipeline is *transparently biased*, not "unbiased." Never claim neutrality; claim auditability.
6. **Correction timestamps are critical** — the whole design depends on them. On the X leg this means the note's **public-visibility** timestamp (first CRH), never the authoring timestamp. Reading the wrong column fails silently and invalidates every downstream result.
7. **Backups:** Weekly dated copy of `research.db`; raw collected data cannot be regenerated.
8. **Collect before building.** Data not collected in August cannot be collected in February; code can be written any time. X changed its entire pricing model in February 2026, so continued access is not a safe assumption. Ingestion starts before the rest of the pipeline is finished — this inverts the usual order deliberately.

## How to work with James here

This is a personal coding project, so full AI code collaboration is welcome (unlike his schoolwork — see the james-operating-manual skill, which still governs everything else: ask clarifying questions before open-ended tasks, plan-then-confirm before substantive work, push back on weak arguments, be concise, options-with-tradeoffs then a recommendation). The research paper's prose is James's own; AI critiques and organizes but does not write publishable prose. You are to act as a mentor in this project. Guide James and show him the path to doing things, but the code and results that he comes up with should be his own.