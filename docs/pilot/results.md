# Pilot results

The numbers and the verdict for each Stage 1 stop condition. Terms are defined in the word list in
`../START-HERE.md`. The conditions are worded in the log (2026-09-27; 1 and 3 reworded 2026-12-18).

<!-- Every blank is marked TODO. Numbers already filled in come from the source named beside them.
     Delete each comment once its section is done. -->

## Summary

| # | Stop condition | Passes if | Result | Pass? |
|---|---|---|---|---|
| 1a | Snope count vs Parekh, r/politics | Unexplained gap is 20% or less of Parekh's count | Gap: +25.186% | Fail |
| 1b | Targets still readable, in the sample | 80% or more | Block 4 | |
| 2 | Median seconds per item, after item 25 | 180 or less | Block 5 | |
| 3 | Zero-shot κ vs my self-agreement κ, same 30 items | Model κ is below self κ − 0.10 | Block 6 | |
| 4 | Prior work already does it | No | Block 2 | |

<!-- Conditions 1b–4 each get a section below when their block is done. -->

---

## 1a. The snope count

**Date run:** 2026-12-29

**Code:** `src/pp/snopes.py` (extract), then `scripts/count_snopes.py` (count), and `scripts/count_deleted.py` (deleted), at commit `1b4e68f`

### Is it the same corpus?

| r/politics, Sept–Dec 2016 | Parekh (Table 1, 146) | Mine (`MANIFEST.md`) | Difference |
|---|---|---|---|
| Submissions | 159,403 | 159,399 | −4 (−0.003%) |
| Comments | 8,499,965 | 8,498,478 | −1,487 (−0.017%) |

| Text missing | Parekh (Table 1) | Mine |
|---|---|---|
| Deleted by user | 194,786 | 437,989 |
| Removed by moderator | 140,092 | 262,833 |

The counts of the corpus match, but the text doesn't fully match, as my corpus has more text deleted by users and moderators. The paper does not specify how deletions are counted.

### The counts

| Count | Snopes | Gap vs Parekh's 8,084 |
|---|---|---|
| My rule (`codebook.md`, section 1) | 10,120 | +2,036 (25.186%) |
| Recount: one snope per target | 9,754 | +1,670 (20.658%) |
| Recount: repeated text counted once | 9,506 | +1,422 (17.590%) |
| Recount: repeated text dropped, then only one snope recorded per target | 9,196 | +1,112 (13.756%) |

By month, my rule: September 2,948; October 2,872; November 2,620; December 1,680. Parekh gives no
monthly counts.

The paper omitted the specific details for deciding what is or is not a snope, only saying "contain a URL that points to one of the two fact-checking websites: Snopes.com and Politifact.com" (146). These three recounts are high level ideas of what could have been done differently, but many factors that differed between my rules and Parekh's for deciding which comments are snopes can't be discerned.

### Differences in counting rules

<!-- The log lists these five to check. A difference is "named" only if the paper lets you
     identify it (log 2026-12-18). For the last column, write: "same rule", "named, explains N",
     or "can't tell, because ...". -->

| What to compare | Parekh | Mine | Does it explain any of the gap? |
|---|---|---|---|
| What is counted | Posts that reply to a target and contain a fact-check link (146) | Same | No |
| Which sites | Snopes and PolitiFact (146) | Same | No |
| Duplicates | Not stated | All kept | Not discernable |
| Months | September–December 2016 (146) | Same | No |
| Deleted or removed since their collection | Collected from Pushshift, date not stated | Collected November 2026 | No; my copy is missing more text, so I should have found fewer snopes |
| How a link is matched | "contain a URL that points to" either site; method not stated (146) | Log 2026-12-28 | Likely, but not verifiable |

### Verdict

- **Gap explained by named differences:** 0
- **Unexplained remainder:** 2,036 snopes, 25.186% of 8,084 (limit: 20%, which is 1,616 snopes)
- **Pass or fail:** Fail
- **What I think caused the gap, marked as a guess:** The largest gap likely comes from differences in how snopes were counted. Much of that specific information was omitted from the paper, thus the conventions came from me. I took a loose approach to counting snopes, trying to make sure everything possible was included. Parekh may not have done this. Counting only unique snopes accounts for 924 of the differences, which leaves 1,112 snopes ambiguous
- **What this means for comparing my results with Parekh's:** TODO

<!-- If 1a fails, the log needs a new entry before any Stage 2 work: continue or not, and why.
     Copy the result and pass/fail into the Summary table too. -->
**Log entry:** TODO (date and title, or "not needed")
