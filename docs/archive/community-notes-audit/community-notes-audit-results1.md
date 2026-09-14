# Community Notes audit — measured results

Snapshot directory: `2026-07-26`  
Run: 2026-07-27T01:05:02.198657+00:00

Notes rows: **2,915,814**  
NoteStatusHistory rows: **3,112,033**

> **Schema drift:** NoteStatusHistory is missing ['latestNonNMRStatus']. Affected sections are degraded, not aborted. Investigate before trusting this run.

Notes with no NoteStatusHistory row: **210,708** (7.2%) — expect a small figure; a large one means a truncated download or a broken join.

## Q5 — Volume

- Date range: 2021-01-28 to 2026-07-24
- Notes that ever reached CRH: **322,178** (11.05%)

Published (first-CRH) notes per month, last 18 months:

| Month | Published notes |
|---|---|
| 2025-02 | 8,942 |
| 2025-03 | 7,144 |
| 2025-04 | 5,205 |
| 2025-05 | 4,595 |
| 2025-06 | 5,598 |
| 2025-07 | 5,467 |
| 2025-08 | 5,706 |
| 2025-09 | 5,654 |
| 2025-10 | 5,940 |
| 2025-11 | 7,311 |
| 2025-12 | 7,875 |
| 2026-01 | 9,029 |
| 2026-02 | 9,284 |
| 2026-03 | 10,739 |
| 2026-04 | 9,850 |
| 2026-05 | 9,915 |
| 2026-06 | 9,274 |
| 2026-07 | 7,213 |

##  — Status tiers (usable sample for the primary specification)

- Tier 1, locked CRH (clean onset): **230,709** (71.6% of CRH)
- Tier 2, currently CRH but unlocked: 17,478 (5.4%)
- Tier 3, flipped out of CRH: 73,531 (22.8%)
- Excluded, retro-locked 2023-01-20 artifact: 460

Transition matrix, first status -> latest status (CRH notes only):

```
latestNonNMRStatus       (none)
firstNonNMRStatus              
CURRENTLY_RATED_HELPFUL  322178
```

## Q4 — Publication lag (the pre-treatment window)

Days from note written to first CRH. This number sets how much
pre-treatment polling is possible; subtract 2 days for the snapshot lag.

| Year | n | median | p25 | p75 | share >= 3d |
|---|---|---|---|---|---|
| 2022 | 2,483 | 0.6 | 0.3 | 4.5 | 26.7% |
| 2023 | 47,836 | 0.3 | 0.2 | 0.8 | 9.6% |
| 2024 | 124,890 | 0.3 | 0.1 | 0.6 | 8.2% |
| 2025 | 81,921 | 0.3 | 0.1 | 0.7 | 7.2% |
| 2026 | 65,048 | 0.3 | 0.2 | 0.7 | 7.6% |

**Read this carefully.** The usable pre-treatment window is (lag - 2 days).
The 'share >= 3d' column is the fraction of published notes where a
prospective baseline is possible at all. If that share is low in recent
years, the design in audit section 6 does not work.

## Q6 — Posts carrying multiple notes

- Distinct posts noted: **1,961,125**
- Posts with >1 note: **558,731** (28.5%)
- Max notes on one post: 112

- Posts with >1 *published* note: 37,949

## Q2 — Media notes (X's own recirculation signal)

- Media notes: **160,817** (5.5% of all notes)
- Media notes, last 12 months: 60,537 (6.3%)

A media note applies to every post containing that image, so a high share
here is direct evidence that content recirculates across posts.

## Q1 — Repeat-noting rate (lexical floor)

Near-duplicate detection over `summary` for published notes. This is a
**floor**: it catches copy-paste and boilerplate, and misses paraphrase.
The semantic rate is strictly higher. Treat a high floor as strong
evidence the construct is real, and a low floor as weak evidence against.

- all notes: 2,467,485 notes -> 81,293 exact-duplicate clusters spanning >1 post, covering 346,552 posts
- published (CRH) notes only: 272,794 notes -> 9,784 exact-duplicate clusters spanning >1 post, covering 37,367 posts

- Sampled published notes: 50,608
- Exact normalised duplicates spanning >1 post: **1,031** clusters
- Notes in such a cluster: 3,811
- Largest cluster: 107 distinct posts

- Near-duplicate pairs across distinct posts (Jaccard>=0.5 on 5-grams): **3,449**
  (from 238,046 candidate comparisons within first-4-word buckets)

### Interpretation

These lexical numbers do not settle the question — they size it. The real
test is running the sentence-transformer retrieval stage over note summaries
and inspecting clusters by hand. If the floor above is already meaningful,
that is worth doing. If it is near zero, the repeat-noting proxy is probably
not the signal to build on, and audit section 6's engagement design is the
stronger path.

## Classification mix

```
classification
MISINFORMED_OR_POTENTIALLY_MISLEADING    2325432
NOT_MISLEADING                            590380
NaN                                            2
Name: count, dtype: int64
```
