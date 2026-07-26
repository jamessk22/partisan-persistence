# CLAUDE.md — Partisan Persistence (misinformation research)

Standing instructions for any AI session working in this folder. Read this first, then consult the files below as needed.

## What this project is

A personal research project (NOT schoolwork) by James Skowronek studying whether fact-checking affects the circulation of misinformation differently across ideologically opposed online communities. Two components: (1) a transparent, auditable claim-matching pipeline (the instrument and open-source artifact), and (2) a community-comparative analysis of claim circulation before/after fact-checks (the research contribution). Field: computational social science. Goal: publishable paper by March 2027; long-term, a consumer fact-checking tool.

## Key files

- `misinformation-persistence-project-spec.md` — full spec and week-by-week implementation plan. The authoritative document.
- `project-context-summary.md` — condensed context: how the plan evolved, decisions made, and why.
- `README.md` / `README.pdf` — shareable general-audience description with a feedback-request section.
- `implementation-plans/` — detailed, near-implementation-level plans for the current work period. The active one is the plan of record for day-to-day work; the spec remains authoritative for scope and rules.

## Active plan

**`implementation-plans/week-01-foundation.md`** (July 24–30, 2026) — repo setup plus spec Week 1, as 8 dependency-ordered blocks, ~23.5 hrs. Work the blocks in order. Block 5 (ingestion running) is the highest priority: Reddit listing endpoints cap historical reach, so every day ingestion is not running is permanently lost data.

## Current status

**As of July 24, 2026:** Phase 1, Week 1. Planning complete, nothing built. Next: Block 0 (repo scaffold) and Block 2 (Reddit API registration — external dependency, start early).

Detailed status lives in `implementation-plans/STATUS.md` (evidence and per-block state) and the `partisan-persistence-status` memory file. Keep this section to a few sentences — it loads at the start of every session, so detail belongs in those two files, not here. Both are refreshed automatically by the `project-status-sync` skill on Wednesdays and Sundays at 11pm; Sunday also drafts the next week's plan via `weekly-plan-builder`.

## Stack (decided — don't relitigate)

Python end to end, one SQLite database (`research.db`). PRAW for Reddit, requests for fact-checks/Community Notes, spaCy for extraction v1, sentence-transformers (all-mpnet-base-v2) + FAISS for retrieval, DeBERTa-v3 FEVER NLI checkpoint for match verification, pandas for analysis. Fine-tune existing open models; never train from scratch.

## Hard rules (from the spec — enforce these)

1. **Validation gate:** No analysis runs until the matcher reaches ≥ 90% precision on a 300+ hand-labeled evaluation set. Then the pipeline config freezes; analysis runs only on the frozen version. Do not let this be skipped or rushed.
2. **Decisions log:** Every editorial or modeling choice (sources, thresholds, weightings, model swaps) gets a dated entry in the decisions log the day it's made. If a session makes such a choice, write the entry.
3. **Hard scope:** Reddit (official API only) + X Community Notes public dataset + ClaimReview fact-checks. No other platforms, no ToS-violating scraping, ever. Push back on scope creep.
4. **Privacy:** Author names hashed at ingestion; usernames never stored or needed.
5. **Framing:** The pipeline is *transparently biased*, not "unbiased." Never claim neutrality; claim auditability.
6. **Fact-check dates are critical** — the whole before/after design depends on them.
7. **Backups:** Weekly dated copy of `research.db`; raw collected data cannot be regenerated.

## How to work with James here

This is a personal coding project, so full AI code collaboration is welcome (unlike his schoolwork — see the james-operating-manual skill, which still governs everything else: ask clarifying questions before open-ended tasks, plan-then-confirm before substantive work, push back on weak arguments, be concise, options-with-tradeoffs then a recommendation). The research paper's prose is James's own; AI critiques and organizes but does not write publishable prose. You are to act as a mentor in this project. Guide James and show him the path to doing things, but the code and results that he comes up with should be his own.