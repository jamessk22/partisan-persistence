# Partisan Persistence — current direction

**Status: PROPOSED, not decided.** Written 2026-08-17; last updated 2026-09-25. The 2026-09-14
log entry holds both this direction and the X / Community Notes design open pending R1. The X
design is set aside in practice; spec v2 is in `archive/` and no work is scheduled against it.
Nothing here is committed.

This document exists so the direction can be handed to someone else and criticized. If you are
reading it as an outside reviewer: the section **"What could be wrong"** is the one worth your
attention, and **"Who proposed what"** tells you which parts came from James and which came from
an AI assistant.

---

## In one paragraph

People correct each other online by linking to fact-checking sites — Snopes, PolitiFact. This
practice is called **snoping**. A 2020 paper (Parekh, Margolin & Ruths) hand-labeled ~2,125 of
these exchanges on Reddit into a six-category typology of *what the snope is doing* — correcting,
answering a request, or something unspecified — and showed the mix differs sharply by community.
They labeled everything by hand, said so, and asked in print for computational tooling to do it
at scale. This project builds that tooling, validates it against their human agreement ceiling,
and applies it to twenty years of Reddit instead of four months.

---

## The question

**Instrument-primary.** The contribution is a capability, not a finding.

> Can the *function* of a fact-check citation in a conversation be classified automatically, at
> human-level reliability — and what does that function look like across communities and across
> twenty years once it can be measured at scale?

**Result sentence with the blank:**
*"A classifier assigns snope function at κ = ___ against human labels, versus κ = 0.62 human–human
agreement; applied to ___ snopes from 2005–2025, the correction share of fact-check use is ___."*

## What it accomplishes

1. **A released dataset and benchmark** for a task that currently has neither.
2. **A working classifier** for a step three researchers had to do by hand.
3. **A measurement that was previously infeasible** — the shape of online correction behavior over
   two decades, rather than one four-month election window.
4. Possibly: **a better typology** than the one that exists, demonstrated by higher annotator
   agreement (see part b).

## Why it might matter beyond the paper

Fact-checking is being withdrawn across platforms since early 2025. Knowing what people actually
*do* with fact-checks — and that most uses are not corrections — is relevant to whether and how
these tools work at all. But this is the secondary justification. The primary one is that the
instrument does not exist and three researchers said they needed it.

---

## What it builds on

**Parekh, D., Margolin, D., & Ruths, D. (2020). "Comparing Audience Appreciation to Fact-Checking
Across Political Communities on Reddit." *WebSci '20*.** DOI 10.1145/3394231.3397904

Key facts, read from the paper:

| | |
|---|---|
| Data source | Pushshift (public; now succeeded by Arctic Shift) |
| Window | Sept–Dec 2016 — **four months** |
| Communities | r/politics, r/The_Donald, r/hillaryclinton — **three** |
| Fact-check sites | Snopes.com and PolitiFact.com **only** (others appeared <30 times) |
| Snopes found | 9,353 total (8,084 / 1,044 / 225) |
| Hand-labeled | **2,125** target–snope pairs |
| Double-coded | only **100** of them |
| Agreement | **Cohen's κ = 0.62** — moderate |
| Categories | 6, applied as a **priority cascade**, not flat multiclass |

**Category mix:** Unspecified is the plurality everywhere (42–48%). Correction is 33% in
r/politics, 26% in r/The_Donald, 15% in r/hillaryclinton.

**Their two stated gaps, quoted:**

> "Lacking readily-available computational systems, we did this labeling manually... Further
> research would benefit from computational machinery for modeling and detecting the turns in
> such a discussion."

> "[R]efining our typology is a promising direction for future work."

---

## Project shape

### Part (a) — automate the existing typology

Rebuild their corpus from Arctic Shift → train a classifier on the six-category cascade →
evaluate against the 0.62 human ceiling → scale to 2005–2025, all of Reddit, and the full
reporterslab.org fact-check site list.

The site-list expansion is free: their restriction to two sites was an artifact of a four-month
window, not a principled choice.

### Part (b) — rebuild the Unspecified category

Unspecified is **not an unexplored category — it is a residual bin created by annotation
failure.** The original codebook had seven categories; *Supporting Arguments* and *Sharing Facts*
were merged into Unspecified because coders could not reliably separate them.

So: cluster the ~960 Unspecified items, derive candidate categories inductively from the clusters,
write a new codebook, then **run a fresh inter-annotator agreement study on it.**

The deliverable is not the clusters. It is: *"an inductively derived typology achieves κ = ___
versus 0.62 for the scheme it replaces."* That claim can fail, which is what makes it a result.

Do (a) first. Its error analysis tells you whether (b) is tractable.

---

## Key numbers for planning

- **Annotation rate:** 30–60 s per item once the codebook is learned. Not a research task per
  item — read two short comments, pick one of six labels. Ambiguous ones go to Unspecified by
  design.
- **Annotation load if labels are unavailable:** ~600 items ≈ 12–20 h total, in 30–45 min
  sessions. Not 6-hour sessions — fatigue degrades κ.
- **Total estimated effort:** ~96–150 h with labels obtained; ~120–190 h if re-annotating.
  **Treat as lower bounds.**
- **Compute:** not a constraint. Fine-tuning a base-size encoder on a few thousand examples runs
  on free Colab.
- **Ceiling:** κ = 0.62. A model at 0.6–0.7 is *at ceiling*, not failing. Report model–human κ
  next to their human–human κ.

---

## Stated preferences vs. open questions

**James's stated preferences — not logged, so not decisions yet** (see `START-HERE.md`, "Gaps in
the log"):
- The contribution is ML / data science, not computational social science.
- Instrument-primary rather than finding-primary.
- Reddit via public archives, not the live API. **This one conflicts with a logged decision:** the
  2026-07-26 entry rejected Pushshift-derived archives. A PENDING entry dated 2026-09-25 reopens it.

**Open — must be resolved before committing:**
1. **Are Arctic Shift / Pushshift-derived archives acceptable?** Logged as rejected on 2026-07-26;
   reopened as PENDING on 2026-09-25, with James leaning yes. Evidence for: four 2025–26 papers
   cite Arctic Shift with a standard citation form. Against: Reddit requested removal of the
   Pushshift archive from Academic Torrents in July 2026, and the July entry's auditability
   argument has not been answered. **Precedent is not permission.** Everything below depends on
   this.
2. **Do Ruths/Margolin have the 2,125 labels, and will they share?** Branches annotation load
   between ~2 h and ~20 h. **Email sent 2026-09-25**; awaiting reply. Follow up if none by
   2026-10-09 (see `START-HERE.md`, open item 3).
3. **Has this already been done?** Two scans are complete (below). Short answer: the *construct*
   is unclaimed, the *neighbourhood* is crowded, and the differentiator rests on three things
   holding together. **Two load-bearing papers are still unread:** PNAS Nexus 2023 (pgad018) and
   arXiv:2601.17601 ("Why They Link").
4. Target venue — affects framing more than content.

---

## What could be wrong

Read this section first if you are reviewing.

1. ~~**The ceiling may make the whole thing unimpressive.**~~ **LARGELY RESOLVED, 2026-08-17.**
   arXiv:2606.04274 finds fine-tuned RoBERTa at 0.62 macro-F1 against 0.50 for the best zero-shot
   LLM on a comparable Reddit task. Zero-shot does not saturate this class of problem. Still run
   the pilot — their task is not this task — but the catastrophic version of this risk is gone.
2. **Clusters in part (b) may split by topic, not function.** Embeddings of short political
   comments tend to recover subject matter (immigration, emails) rather than what the snope is
   doing. That would look tidy and mean nothing.
3. **Labels are noisy.** ~2,025 of 2,125 items were single-coded. A model trained on them
   inherits one person's idiosyncrasies.
4. **2016 may not generalize.** The classifier is trained on four months of one election. Applying
   it to 2005–2025 assumes the language of snoping is stable. It probably isn't, and that is both
   a threat and possibly an interesting finding.
5. **Part (b) attempts what trained humans gave up on.** Modern models may do better. They may
   also not.
6. **The archive may be off-limits, or may disappear.** Off-limits if the 2026-07-26 rejection
   stands; gone if access is withdrawn. Settle the first, then download early.

---

## Prior-work findings

From two scans on 2026-08-17 (ten searches, then a second pass against the sharpened direction),
plus the 2026-08-11 starred-opportunities review. **The space is not empty and not closed.**
Ordered by what still needs action.

### Still unread and load-bearing

- **"Engagement with fact-checked posts on Reddit," *PNAS Nexus* 2(3): pgad018, 2023.**
  Collected all Reddit posts and comments 2016–2018 and searched for links to PolitiFact, Snopes,
  and the Washington Post Fact Checker. This retracted the first scan's claim that "twenty years
  is unclaimed": the longitudinal claim narrows to "nobody has done **twenty** years, and nobody
  has classified **function**." **Read before writing anything about scale.**
- **"Why They Link: An Intent Taxonomy for Including Hyperlinks in Social Posts,"
  arXiv:2601.17601 (Jan 2026).** A hyperlink-intent taxonomy — the nearest work to part (a) found
  by the starred-opportunities review. If it already does fact-check-citation intent well, part
  (a)'s shape changes. See `prior-work/starred-opportunities-review.md`, O2.
- **"Corrective or Backfire: Characterizing and Predicting User Response to Social Correction,"
  *ACM WebSci 2024*.** DOI 10.1145/3614419.3644004 · arXiv:2403.04852.

### Read, and resolved in James's favour — the ceiling risk

**"Long Live Fine-Tuning: Task-Specific Transformers Outperform Zero-Shot LLMs for Misinformation
Response Classification on Reddit."** arXiv:2606.04274, June 2026. Lee, Tian, Brillantes,
Mihăiță & Rizoiu, University of Technology Sydney. <https://arxiv.org/abs/2606.04274>

- 900 Reddit comments across three PolitiFact-verified claims (environment, health, immigration).
- Labels: **belief / fact-check / other** — stance toward the claim.
- **Fine-tuned RoBERTa 0.62 macro-F1 vs. best zero-shot 0.50** (Claude Haiku 4.5), across nine
  models in three paradigms.

Three consequences:

1. **It is a different construct.** Theirs is *stance toward a claim*. Parekh's is *function of a
   fact-check citation* (correcting / answering a request / unspecified / off-target). Related,
   not the same. **Part (a) survives.**
2. **It pre-answers the pilot's central question.** Zero-shot LLMs lose to a fine-tuned encoder by
   12 points, worst on the implicit, affective category.
3. **It is a methodological template and a citable baseline.** Fine-tuned encoders vs. zero-shot
   across paradigms is close to what part (a) needs.

*Coincidence warning: their 0.62 macro-F1 and Parekh's 0.62 κ are unrelated quantities that happen
to share a number. Do not conflate them in writing.*

### The neighbourhood — position against it

Snope-function classification is a cousin of **counterspeech strategy classification**, an
established subfield with surveys and an ACL 2025 tutorial. It is related to **stance detection**
but distinct — the target is the *type of response*, not attitude toward an entity.
Consequence: **part (a) is not a novel task type.** Its contribution narrows to this typology,
this corpus, and this scale.

- "NLP for Counterspeech against Hate: A Survey and How-To Guide." arXiv:2403.20103
- "A Taxonomy of Response Strategies to Toxic Online Content." arXiv:2509.09921

Counter-misinformation reply research on Twitter has **large** public datasets:

- **55,549 triples** of misinformation tweet / counter-reply / response-to-counter-reply, with a
  response taxonomy — "Corrective or Backfire" (above)
- **690,047 pairs** of misinformation tweets and counter-misinformation replies — "Characterizing
  and Predicting Social Correction on Twitter," arXiv:2303.08889
- Corrective / neutral / backfire response prediction at F1 0.816

Also confirming Candidate 1 is closed: *"Political Bias and Factualness in News Sharing Across
more than 100,000 Online Communities"* analysed **550 million Reddit links, 2015–2019**, annotated
with Media Bias/Fact Check ratings.

A reviewer will ask: *why is a 2,125-item Reddit set interesting beside 690k Twitter pairs?* The
defensible answer:

1. **Different construct** — function of a fact-check *citation*, not stance toward a claim or
   reaction to a correction.
2. **Different affordance** — Reddit gives threaded structure and a signed score (up/down); Twitter
   gives neither. Parekh's whole appreciation analysis depends on this.
3. **Different span** — two decades, not one window.

If those three do not hold up, the project is a small Reddit replication of a larger Twitter
literature, and should be reconsidered.

### Direct warning for part (b)

**LLMs are documented as unreliable at inductive coding.** GPT-4 reached κ ≈ 0.71 applying an
existing codebook (deductive), but when generating codes inductively, **only 31% of produced
codes matched human-generated ones.** Part (b) is the inductive case — the hard one.

Counterweight: LLM-assisted codebooks have been rated *more* comprehensive by independent
reviewers, and LLMs show **higher internal consistency than human coders** on deductive tasks.
That complicates the κ = 0.62 "ceiling" — consistency is not accuracy, but a model may be more
self-consistent than the humans who produced its labels.

- "Concept Induction: Analyzing Unstructured Text with High-Level Concepts Using LLooM."
  arXiv:2404.12259 — an actual method for this, not a warning.
- "Exploring Inductive and Deductive Qualitative Coding With AI" (Penn State)
- "Data Plus Theory Equals Codebook: Leveraging LLMs for Human-AI Codebook Development" (JEDM)

### What appears genuinely open

- **Nobody has automated this specific typology.** No hits for snope-function classification —
  pending the two unread papers above.
- **Parekh et al. has only ~6 citations in 6 years.** Read this both ways: the extension space is
  uncontested, *and* the community has not treated the paper as important. A low-citation base
  paper is easier to extend and harder to convince anyone to care about.

### The differentiator, one sentence

*Function classification of fact-check citations, on threaded scored discussions, across twenty
years* — each of the three doing necessary work. Drop any one and a bigger existing paper covers it.

### Revised read

The strongest surviving contribution is a **dataset-and-benchmark paper**: a released,
well-annotated corpus spanning twenty years, with baselines (fine-tuned vs. zero-shot), plus
analysis of what makes the task hard. The classifier is the enabling instrument, not the
headline; the longitudinal measurement is the demonstration. This framing stays ML/DS rather than
computational social science.

---

## Immediate next actions

1. ~~**Email Ruths and Margolin** asking whether the annotated dataset is available.~~
   **Sent 2026-09-25** to derek.ruths@mcgill.ca (the address on his McGill page, replacing the
   derekruths.com one listed here before) and dm658@cornell.edu. Asked them to forward to Deven
   Parekh, the first author, if he holds the data. Awaiting reply.
2. **Settle the archive question** by finishing the 2026-09-25 PENDING entry in
   `decisions-log.md`. R1 depends on it.
3. **Read PNAS Nexus pgad018 and arXiv:2601.17601.** About three hours; both could change part (a).
4. **5-hour de-risking pilot (R1).** Rebuild ~100 target–snope pairs from r/politics 2016 out of
   Arctic Shift, label them against the published codebook, run a zero-shot LLM on the same
   items, compare. Tests corpus reproducibility, personal annotation rate, and the ceiling — all
   before committing 100+ hours.

---

## Who proposed what

Recorded deliberately, because the risk this project is managing is James adopting reasoning he
did not do.

- **James:** the original interest in misinformation and correction; the decision to leave the
  Community Notes / X design; all three original candidate questions; the choice of ML/DS over
  computational social science; **the idea to treat the Unspecified category unsupervised rather
  than forcing the two abandoned labels.**
- **Claude:** the criteria framework; the literature and data-landscape surveys; the correction
  that Candidate 2 should be supervised rather than unsupervised; identifying the κ ceiling and
  the seven-to-six category merge from the paper; the "prove the new typology by agreement gain"
  framing; effort estimates.
- **Parekh, Margolin & Ruths:** the typology, the corpus design, and both stated gaps.

If a reviewer disagrees with something, this table says who to argue with.

---

## Related documents

- `docs/research-question-criteria.md` — the standard this direction was tested against
- `docs/reading-list.md` — what to read, tiered
- `docs/decisions-log.md` — where this gets ratified or rejected
- `docs/prior-work/starred-opportunities-review.md` — the seven opportunities this direction was chosen from
- `docs/START-HERE.md` — the decided/open ledger
