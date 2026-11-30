# CLAUDE.md — Partisan Persistence

Standing instructions for any AI session working in this folder.

## Read this first

**`docs/START-HERE.md`** — status, the next step, the stages, and the word list. **Status is
written only there.** Do not restate it in this file, the README, a plan, or anywhere else; link
to it instead. Update it at the end of every working session.

Then **`docs/direction.md`** for the adopted direction, and **`docs/decisions-log.md`**, which
outranks every other document here including this one. A later log entry overrides any spec.

## What this project is

A personal research project (**not schoolwork**) by James Skowronek on how people use fact-checks
in online conversation. The goal is a publishable paper. James's longer-term interest is a
transparent consumer fact-checking tool; the current direction does not build toward that
(2026-11-09 audit), so do not describe it as a step on the way.

**The direction was adopted on 2026-09-27** (see `docs/decisions-log.md`): automated
classification of fact-check citation *function* on Reddit public archives (Arctic Shift), built on
Parekh, Margolin & Ruths (2020), written up in `docs/direction.md`. It is instrument-primary. The
adoption comes with **kill criteria**, tested in Stage 1 (the Pilot; older documents call it R1):
if Stage 1 meets any of them, the direction gets a new log entry before any Stage 2 work. The X /
Community Notes design is the **named fallback**, not the plan. Anything in `docs/archive/`
describes a superseded design or plan; do not plan from it.

## Stack

Python end to end. Decided and not up for relitigation: fine-tune existing open models rather than
training from scratch, and keep everything above ingestion platform-agnostic so a second venue is
an adapter rather than a rewrite.

**Not settled under the adopted direction.** The spec's stack — spaCy extraction, mpnet + FAISS
retrieval, DeBERTa-v3 FEVER NLI verification — was designed for claim *matching*. The adopted
direction needs text *classification* (fine-tuned encoders on a six-category typology), which is a
different problem. Do not carry the old stack forward as though it were decided.

## Hard rules — enforce these

1. **Validation gate.** No analysis until the instrument reaches ≥90% precision on a 300+
   hand-labeled evaluation set. Then the config freezes and analysis runs only on the frozen
   version. Do not let this be skipped or rushed. *This bar was written for the old matching
   design. Its rewrite for classification is PENDING (log 2026-09-28; decision G in
   `START-HERE.md`), and until that is decided the rule stands as written.*
2. **Decisions log.** Every editorial or modeling choice gets a dated entry the day it is made,
   in the format `## YYYY-MM-DD — Title` followed by **Decision:** / **Alternatives considered:** /
   **Consequences:**. **First person where the entry is about James** — "I have no institutional
   affiliation," not "the researcher has none." Third person for the project, the pipeline, and
   external actors. A choice not yet made is logged `PENDING` and explicitly marked NOT DECIDED,
   never backfilled to look settled. The log's honesty is what the auditability claim rests on.
   **Every new entry gets a row in the log's Index (date, status, title) in the same edit.** When
   a later entry resolves or supersedes an earlier one, update the earlier entry's Index row,
   not the entry itself.
3. **Hard scope.** No collection that breaks terms James has agreed to, and no source whose own
   terms prohibit research use. Reddit's *Data API* and Reddit for Researchers are closed to this
   project. **Arctic Shift public archives are approved** (2026-09-27 entry, superseding the
   2026-07-26 rejection). The tension with Reddit's Responsible Builder Policy is disclosed in the
   paper, never hidden. Bluesky, Mastodon, and YouTube are rejected — do not re-propose without
   new information. Telegram was deferred on a milestone of the X leg, which is now only the
   fallback, so it is not scope. Push back hard on scope creep; this project has already lost one
   venue.
4. **Privacy.** Author identifiers hashed at ingestion; usernames never stored in any author
   field or needed. Text (`body`, `title`, `selftext`) is stored as written, `/u/name` mentions
   included, and is **never released**: only IDs, labels, and counts leave the project (log
   2026-11-26). The hashing scheme is logged 2026-09-29. The kept raw archive has `author` hashed
   too (log 2026-11-26, amending the 2026-09-29 cleaned-only rule).
5. **Framing.** The pipeline is *transparently biased*, not "unbiased." Claim auditability, never
   neutrality.
6. **Timestamps are load-bearing.** Whatever the venue, reading the wrong time column fails
   silently and invalidates everything downstream.
7. **Backups.** Dated copies of the database and of James's labels; raw collected data cannot
   be regenerated.
8. **Collect before building.** Data not collected now may be uncollectable later. Archive access
   is under active pressure. Further pulls follow the corpus-scope decision.

## How to work with James here

The `james-operating-manual` skill governs the basics: ask clarifying questions before open-ended
tasks, plan and confirm before substantive work, push back on weak arguments, be concise, give
options with tradeoffs and then a recommendation.

**Who writes what** (decided 2026-11-09, see the log):

- **Claude builds the data pipelines:** downloading, cleaning, and storing data, plus helper tools
  and their tests. James reviews them and should be able to say what each piece does.
- **James writes the code the paper has to justify:** what counts as a snope, how items are
  sampled, how results are scored, and the classifiers. For this code Claude is a mentor: show the
  path, review, and critique, but do not write it.
- **James does the labeling and makes the decisions.** The paper's prose is his own; AI organizes
  and critiques, and does not write publishable prose.

**Write in plain language.** James should be able to explain any sentence in these documents to
someone else. Explain a technical term where it first appears, and add it to the word list in
`START-HERE.md` before using it elsewhere. Use the stage names from `START-HERE.md` (Pilot, Data
set, Labels, Classifier, Paper), not "R1–R4."

**Keep the paperwork small.** Plan one block of work ahead, no further. Log the choices that
change what the paper can claim; engineering settings belong in code comments.
