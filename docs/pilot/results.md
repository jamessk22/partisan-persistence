# Pilot results

The numbers and the verdict for each Stage 1 stop condition. Terms are defined in the word list in
`../START-HERE.md`. The conditions are worded in the log (2026-09-27; 1 and 3 reworded 2026-12-18;
3 amended 2026-12-31).

## Summary

| # | Stop condition | Passes if | Result | Pass? |
|---|---|---|---|---|
| 1a | Snope count vs Parekh, r/politics | Unexplained gap is 20% or less of Parekh's count | Gap: +25.186% | Fail |
| 1b | Targets still readable, in the sample | 80% or more | 95% readable | Pass|
| 2 | Median seconds per item, after item 25 | 180 or less | Block 5 | |
| 3 | Zero-shot κ vs my self-agreement κ, same 100 items | Model κ is below self κ − 0.10 | Block 6 | |
| 4 | Prior work already does it | No | Block 2 | |

<!-- Conditions 2–4 each get a section below when their block is done. -->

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

| What to compare | Parekh | Mine | Does it explain any of the gap? |
|---|---|---|---|
| What is counted | Posts that reply to a target and contain a fact-check link (146) | Same | No |
| Which sites | Snopes and PolitiFact (146) | Same | No |
| Duplicates | Not stated | All kept | Can't tell, because the paper doesn't say. Dropping repeats would remove 924, but nothing shows Parekh did that |
| Months | September–December 2016 (146) | Same | No |
| Deleted or removed since their collection | Collected from Pushshift, date not stated | Collected November 2026 | No; my copy is missing more text, so I should have found fewer snopes |
| How a link is matched | "contain a URL that points to" either site; method not stated (146) | Log 2026-12-28 | Can't tell, because the paper doesn't give its method. Rough check (Claude, 2026-12-29, not a result): the strictest link rule I could defend still leaves 9,931, so the loose link rule explains at most 189. Parekh's method may have missed links that mine finds |

### Verdict

- **Gap explained by named differences:** 0
- **Unexplained remainder:** 2,036 snopes, 25.186% of 8,084 (limit: 20%, which is 1,616 snopes)
- **Pass or fail:** Fail
- **What I think caused the gap, marked as a guess:** I don't know. Much of the specific information on how snopes were counted was omitted from the paper, thus the conventions came from me. I took a loose approach to matching links, but that explains little: a rough check with the strictest link rule I could defend still leaves 9,931 snopes (Claude, 2026-12-29, not a result), so the loose link rule explains at most 189 of the 2,036. Parekh's method may have missed links that mine finds, but the paper gives no way to check. Counting only unique snopes would account for 924, but the paper does not say Parekh did that, so it is a guess and not an explanation. Even then 1,112 snopes are left with no cause I can name
- **What this means for comparing my results with Parekh's:** The results can not be directly compared, so a decision should not rest on meeting their κ = 0.62 number. The main place where the comparison matters is in the percentage of snopes that fit into each labelling category. If there is a gap, it can not be directly explained by labelling, as their set of snopes will be different from mine. 

**Log entry:** 2026-12-29 — Kill criterion 1a is met; the direction continues, and comparisons with Parekh's counts carry a caveat

---

## 1b. Readable targets

**Date run:** 2026-12-30

**Code:** `src/pp/pairs.py`, at commit `0c58f26`; rates counted with `count_readable.py`

**What counts as readable:** the target is in the corpus, and its text is not `[deleted]` or
`[removed]`. For a post, "text" is the body, so a deleted post counts as unreadable even though its
title and URL survive.

### The rates

| | Snopes | Readable | Rate |
|---|---|---|---|
| Sample (decides 1b) | 100 | 95 | 95% |
| All snopes | 10,120 | 9475 | 93.626% |

**Boundary cases:** 7 (5 comments, 2 posts) of the unreadable targets are missing only because they were posted before
2016-09-01, when the corpus starts (all snopes; 0 in the sample)

### About the sample

- **Repeated texts (decision J, log 2026-12-30):** 0 repeated within the 100; 6 of the 100 repeat a text found elsewhere in the 10,120
- **Most pairs from one thread (same `link_id`):** 3

### Verdict

- **Pass or fail:** Pass (limit: 80% of the sample)
- **How this compares with the extra deleted text found in 1a:** Even though my corpus has roughly twice as much deleted text, the amount of readable targets doesn't seem to be affected. Across the whole corpus, Parekh had 3.9% of all posts and comments unreadable, whereas I have about 8.1% unreadable. But, for the snopes only, 7.0% of Parekh's labelled snopes had unreadable targets, whereas only 6.4% of all of my snopes have unreadable targets.
