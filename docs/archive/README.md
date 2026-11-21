# Archive

Superseded documents, preserved rather than deleted. The project's auditability claim rests on the
record staying intact, so nothing here is removed — but **nothing here should be planned from
either.** See `../START-HERE.md` for what is current.

| File | What it was | Why it is here |
|---|---|---|
| `spec-v1-pre-reddit-closure.md` | The original project spec | Written before Reddit's Data API was found closed to this project (logged 2026-07-26). Preserved unedited as the record of what was planned first. |
| `spec-v2-x-leg.md` | The X / Community Notes spec, adopted 2026-07-26 | Was the spec of record. The X design was left during the August 2026 reassessment; see `../direction.md`. Still the best written account of the claim-linked treated/control design if X ever returns. |
| `project-context-summary.md` | Condensed narrative of how the plan evolved | Stops at July 2026, so it describes the pivot *into* the X design and not out of it. |
| `question-criteria-superseded.md` | First pass at research-question criteria, 2026-07-28 (originally `question-criteria.md`) | Absorbed into `../research-question-criteria.md` (written 2026-08-06; this file archived 2026-09-14), which covers the same ground with the instrument/finding split added. Kept because it is the earlier reasoning, not because anything is missing from it. |
| `plans/` | The two X-era implementation plans: `week-01-foundation.md` (Reddit ingestion, sealed 2026-07-26) and `week-02-x-leg-foundation.md` (X leg, sealed 2026-09-25) | Both describe abandoned designs. Kept as the record of what was intended versus what happened. |
| `community-notes-audit/` | The Community Notes viability audit and its two result runs | Real measured work over 2.9M notes, and it answered its question (yes, viable). It served the X design only. **Cite `-results2.md`, never `-results1.md`** — the first run's status-transition matrix was broken by a wrong column name. |
| `pre-cleanup-2026-11-09/` | Copies of eight files as they stood before the 2026-11-09 cleanup: `CLAUDE.md`, `README.md`, `START-HERE.md`, `direction.md`, `decisions-log.md`, and three files from `plans/` | The cleanup made `START-HERE.md` the only file that carries status and rewrote or trimmed the others. These are the earlier versions, including edits that were never committed. |
| `data-science-roadmap-rev5.html` | The old Data Science Project Roadmap page, rev. 5 (2026-10-13) | Replaced on 2026-11-09 by the Partisan Persistence Roadmap. Holds the shelved Alumni app cards and the full skills tables, which the new roadmap leaves out. |

## Old paths → current paths

These files are preserved unedited, so they cite locations that have since moved. The decisions
log carries the same map.

| Cited as | Now at |
|---|---|
| `docs/project-information/project-specs/partisan-persistence-project-spec.md`, `…-spec.md` (v1) | `spec-v1-pre-reddit-closure.md` |
| `docs/project-information/project-specs/partisan-persistence-project-spec-v2.md` | `spec-v2-x-leg.md` |
| `docs/community-notes-audit/…` | `community-notes-audit/…` |
| `docs/implementation-plans/`, `implementation-plans/` | `plans/` |
| `question-criteria.md` | `question-criteria-superseded.md` |

## Stale headers to ignore

- `community-notes-audit/community-notes-audit.md` says the measured half is "still pending." It
  is not: both runs are complete, and `-results2.md` is the one to cite.
- `spec-v2-x-leg.md` says "SPEC OF RECORD." It stopped being so in August 2026 (decisions log
  2026-09-14).
- `project-context-summary.md` ends its "Current status" at 2026-07-27.
- `plans/week-01-foundation.md` says `implementation-plans/` must stay gitignored. Plans have been
  tracked in git since 2026-09-14, on purpose, so they are backed up.

## The X-era findings worth not losing

If the X leg is ever revived, these are the measured results that would matter, all from
`community-notes-audit/community-notes-audit-results2.md`:

- Publication lag killed the pre/post panel design.
- A 22.8% flip-out rate is what made treatment an interval rather than a flag.
- 210,708 notes (7.2%) have no `NoteStatusHistory` row, identical across two runs, so not a
  download artifact. Unresolved.

The raw 2.2 GB snapshot at `data/raw/community_notes/2026-07-26/` is gitignored, non-regenerable in
practice, and exists in one copy on one machine.
