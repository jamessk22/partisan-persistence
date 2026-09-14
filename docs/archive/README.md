# Archive

Superseded documents, preserved rather than deleted. The project's auditability claim rests on the
record staying intact, so nothing here is removed — but **nothing here should be planned from
either.** See `../START-HERE.md` for what is current.

| File | What it was | Why it is here |
|---|---|---|
| `spec-v1-pre-reddit-closure.md` | The original project spec | Written before Reddit's Data API was found closed to this project (logged 2026-07-26). Preserved unedited as the record of what was planned first. |
| `spec-v2-x-leg.md` | The X / Community Notes spec, adopted 2026-07-26 | Was the spec of record. The X design was left during the August 2026 reassessment; see `../direction.md`. Still the best written account of the claim-linked treated/control design if X ever returns. |
| `project-context-summary.md` | Condensed narrative of how the plan evolved | Stops at July 2026, so it describes the pivot *into* the X design and not out of it. |
| `question-criteria-superseded.md` | First pass at research-question criteria, 2026-07-28 | Absorbed into `../research-question-criteria.md` (2026-08-06), which covers the same ground with the instrument/finding split added. Kept because it is the earlier reasoning, not because anything is missing from it. |
| `community-notes-audit/` | The Community Notes viability audit and its two result runs | Real measured work over 2.9M notes, and it answered its question (yes, viable). It served the X design only. **Cite `-results2.md`, never `-results1.md`** — the first run's status-transition matrix was broken by a wrong column name. |

## The X-era findings worth not losing

If the X leg is ever revived, these are the measured results that would matter, all from
`community-notes-audit/community-notes-audit-results2.md`:

- Publication lag killed the pre/post panel design.
- A 22.8% flip-out rate is what made treatment an interval rather than a flag.
- 210,708 notes (7.2%) have no `NoteStatusHistory` row, identical across two runs, so not a
  download artifact. Unresolved.

The raw 2.2 GB snapshot at `data/raw/community_notes/2026-07-26/` is gitignored, non-regenerable in
practice, and exists in one copy on one machine.
