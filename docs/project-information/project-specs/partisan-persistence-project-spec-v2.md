# PARTISAN PERSISTENCE: MEASURING WHAT HAPPENS TO A CLAIM AFTER IT IS PUBLICLY CORRECTED

**Project specification and implementation plan — version 2**
James Skowronek — July 2026

---

> **SPEC OF RECORD.** Adopted 2026-07-26 (decisions log, "DECIDED: X-primary claim-linked
> design adopted; Telegram deferred"). Successor to `partisan-persistence-project-spec.md`
> (v1), which is preserved unedited as the pre-pivot record. Do not plan from v1.
>
> **Scope of the decision.** The X-primary claim-linked design is accepted. **Telegram is
> not in scope** — it is a deferred possible extension, triggered by a milestone rather than
> a date: the decision is made when the X-leg analysis is finishing (see § 8). Everything in
> this document marked *conditional* depends on that later decision and is not scheduled
> until it is made.
>
> **Still unresolved, but not gating:** the two \$5 X API access tests and a clean re-run of
> the Community Notes audit. These shape budget and cohort size, not the design.
>
> **Precedence unchanged:** `docs/decisions-log.md` overrides this document. A later entry
> beats an earlier spec, always.

---

## 1. Overview

This project studies how misinformation behaves after it has been publicly corrected. Rather than asking whether misinformation is widespread (a settled question), it asks a sharper one: when a claim is corrected, does its circulation actually decline — and does that depend on the claim's politics and on the structure of the space it is circulating in?

The project has two components:

1. **A claim-matching pipeline** — a fully transparent, auditable ML system that extracts claims from social media posts and matches them against a dated corpus of corrections. Every design decision (source lists, weightings, thresholds) is documented and inspectable. This pipeline is the research instrument and a standalone open-source contribution.
2. **A correction-response analysis** — using the pipeline to compare what happens to posts that received a visible correction against comparable posts that did not, and to track whether corrected claims resurface in new wording.

**What changed from v1, in one paragraph.** v1 built both components on Reddit, whose subreddits gave bounded, self-labeled ideological communities with threaded discussion. In July 2026 Reddit closed API access to unaffiliated researchers as a matter of policy. Bluesky, Mastodon, and YouTube were surveyed and each rejected for a specific, documented reason. The venue is now X, reached through the free Community Notes dataset. The component structure, the pipeline stages, the validation gate, and the framing commitments are unchanged; the venue, the comparison design, and the ideology dimension are not.

The field this sits in is computational social science. The methods are data science end to end: data engineering against rate-limited and cost-metered APIs, embedding models and semantic retrieval, transformer inference, validated evaluation, time-series analysis, and clustering. The political question is the application domain, not the discipline.

**The instrument is now the primary contribution.** v1 treated the pipeline as infrastructure serving an empirical claim. That ordering is inverted here, for three reasons: a methods contribution has a lower credibility barrier for an unaffiliated author; a portable instrument survives the next platform closure while a venue-specific empirical finding does not; and validating an instrument is bounded work, while chasing a clean causal estimate across platforms is not.

## 2. Research question

**Primary question:** Does a public correction reduce the circulation of a claim, and does that effect depend on the claim's political valence and on whether the audience is segregated?

The literature term for the second conditional is **platform affordances** — the structural features of a platform that shape how information moves through it.

**Sub-questions:**

1. **Effect** — When a post receives a publicly displayed correction, does engagement with it slow relative to comparable posts that were flagged but never publicly corrected?
2. **Resurfacing** — Do corrected claims reappear later on new posts, in new wording, and at what rate?
3. **Valence** — Does the political valence of a claim predict how effective its correction is?
4. **Segregation** — Does any of this differ in a segregated venue, where a correction must travel in from outside rather than appearing attached to the claim?

**Hypothesis:** Corrections reduce circulation overall, but the effect is weaker for claims that flatter the audience's politics, and resurfacing in new wording partially offsets the measured decline. A null result — corrections work equally everywhere — is a real finding and gets reported as one.

**Sub-question 4 is conditional and currently out of scope.** It is answerable only if the deferred second venue goes ahead — a decision triggered when the X-leg analysis is finishing, not on a fixed date (§ 8). Sub-questions 1–3 stand alone and constitute a complete paper without it. Nothing in the plan below depends on sub-question 4.

## 3. Goals

**Research goal:** A rigorous, publishable paper answering the questions above, completed around February–March 2027.

**Primary artifact:** An open-source, documented claim-matching pipeline with a public validation benchmark, written platform-agnostically above the ingestion layer.

**Long-term goal (out of scope for the paper):** A usable consumer tool for transparent, auditable claim verification, in the spirit of the Jubilee live fact-check format.

## 4. Data sources

All sources are public datasets or paid API access under terms that permit this use. No ToS-violating collection, ever, and no source whose terms prohibit research use.

| Source | Role | Access | Cost |
|---|---|---|---|
| X Community Notes public dataset | **Primary trigger.** Identifies which posts carry a correction, when it became visible, and which notes were written but never published. | Public download, daily release, ~2-day lag | Free |
| X API v2 | **Targeted lookup only.** Hydrates posts the Community Notes data has already flagged; repeated fetches build engagement trajectories. | Pay-per-usage credits | \$0.005/post read; ~\$100 ceiling |
| ClaimReview fact-checks | Ground truth for professional corrections; the platform-agnostic intervention. | Google Fact Check Tools API + ClaimReview markup | Free |
| Telegram public channels | **Deferred — not currently in scope.** Possible second venue reached through shared claims; decided when the X-leg analysis is finishing (§ 8). | Official API | Free |

**Why the free dataset drives the paid one.** Broad search on X is unaffordable and, at the pay-per-usage tier, impossible beyond a 7-day window. Letting the free Community Notes data select which posts to look up removes the need to search at all. Cost then scales with the number of tracked posts, not with the volume of political discourse.

**Rejected sources, with reasons** (do not re-propose without new information): Reddit — research permitted only via a program requiring university affiliation. Bluesky — open access, but ~8% right-leaning link share and ~0.14% questionable-domain posts leave no opposed community and a near-zero dependent variable. Mastodon — open API, but many instance policies explicitly prohibit research collection. YouTube — good fit, but API terms require stored comment text to be deleted or refreshed every 30 days.

**The ideology dimension.** X has no bounded communities, so v1's subreddit ideology labels have no analog. Communities are replaced by **claim political valence**, scored from the media domains a claim's posts link to, against a published external media-bias dataset. This suits the framing rule: the ideological judgment lives in a citable external source a reviewer can inspect and dispute, not in my own classification.

**Correction timestamps are critical.** The design depends on knowing when a correction became *visible*. On the X leg this is the note's first CURRENTLY_RATED_HELPFUL timestamp, never the authoring timestamp. The two differ by a median of ~0.3 days and reading the wrong one fails silently.

## 5. System architecture

Five stages. Design decisions at each stage are logged so the full system is auditable.

1. **Ingestion** — Community Notes dumps and the ClaimReview corpus on a schedule, plus targeted X API post lookups, into a single SQLite database. Author identifiers hashed at ingestion. **This is the only platform-dependent layer.** Everything above it is written so a second venue is an adapter, not a rewrite — a load-bearing constraint, not a preference.
2. **Claim extraction** — Identify check-worthy factual claims within post and note text. Rule-based v1 (spaCy sentence segmentation plus heuristics); upgrade to a fine-tuned model only if validation demands it.
3. **Embedding and retrieval** — Encode claims with a sentence-transformer (all-mpnet-base-v2). FAISS index; retrieve top-k candidates above a cosine floor, tuned during validation. Retrieval runs claim-to-fact-check *and* claim-to-claim, the latter powering both resurfacing detection and cross-venue claim linkage.
4. **Match verification** — A DeBERTa-v3 NLI model on a FEVER checkpoint confirms two texts assert the same claim, bidirectionally, filtering topical-but-different matches.
5. **Aggregation and analysis** — Matched claims feed tables keyed by claim, cohort, and time relative to the correction.

**Modeling decision (unchanged):** fine-tune existing open models, never train from scratch.

## 6. Validation

Unchanged from v1 in substance, and now the most important section in this document — if the instrument is the contribution, its validation *is* the result.

- Hand-label an evaluation set of at least 300 candidate matches as correct, wrong, or ambiguous, sampled stratified across similarity scores. Write the rubric before labeling.
- Target precision above 90% before any analysis runs. Iterate thresholds, extraction rules, and NLI cutoffs to reach it.
- Freeze the pipeline configuration on success. Analysis runs only on the frozen version.
- Publish the evaluation set alongside the pipeline as a benchmark.

**Two additions.**

*Media notes as a bootstrap.* X applies a media note to every post containing the same image, so it has already published a large machine-labeled grouping of "distinct posts, same content" — 160,817 notes. Machine labels cannot validate a machine, so this does not replace the hand-labeled set. It can cheaply pre-tune clustering thresholds before hand-labeling starts.

*Per-platform gating — CONDITIONAL, and one of the inputs to the Telegram decision.* If a second venue ever proceeds, the gate should arguably apply per platform, since text distributions differ and a matcher validated on one is unvalidated on the other. That means two labeled sets and roughly double the labeling burden. Price this in when the Telegram trigger fires, rather than discovering it afterward. Moot if Telegram is declined.

**Leakage rule.** Partition evaluation and analysis data **by claim**, not only by date. A claim used to tune thresholds must not appear in the analysis set.

## 7. Analysis plan

**The core comparison is treated versus control, not before versus after.** Only ~11% of Community Notes ever become publicly visible. The other ~89% are notes someone wrote about a post that never displayed. Both populations were flagged as misleading by a human rater; only one received the public correction.

- **Treated:** post carried a note that reached CRH and was publicly displayed. **Primary specification uses Tier 1 — locked CRH, clean onset — 230,709 notes (71.6% of all published notes),** where treatment is permanent and unambiguous.
- **Control:** post carried a note that was written but never published.

Note display can be withdrawn: 22.8% of published notes leave CRH, almost entirely by reverting to NEEDS_MORE_RATINGS rather than being reversed on the merits (only 28 notes of 322,178 ever reach CURRENTLY_RATED_NOT_HELPFUL). Those posts are not contaminated data — display duration is a **dose variable**, and they form a dose-response robustness sample.

*Why not before/after.* Measured: median lag from note written to first CRH is 0.3 days, against a ~2-day data-release lag. No pre-treatment observation exists for ~92% of published notes, and the share with a usable 3+ day lag has been stable since 2023. A within-post pre/post design is not executable. A supplementary sample of slow-publishing notes (~700/month) retains a genuine pre-window but skews toward contested claims and must be reported as such.

1. **Trajectory construction** — For each tracked post, engagement metrics at each fetch, aligned to time relative to the correction (treated) or to note authoring (control). Dense early sampling, sparse later, since any suppression effect should land in the first 24–72 hours.
2. **Effect estimation** — Compare treated and control trajectories. Model group differences with attention to the fact that assignment is not random; state plainly what the comparison does and does not identify.
3. **Valence moderation** — Test whether claim political valence predicts the size of the correction effect. Report both directions whatever the result.
4. **Resurfacing detection** — Cluster claim variants in embedding space. A corrected claim reappearing in new wording counts toward persistence, and the resurfacing rate is itself an outcome. Repeat-noting is a measured floor: 9,784 duplicate note clusters span 37,367 posts.
5. **Cross-venue extension (conditional)** — For claims present in both venues, compare direction of effect only. Measures are not commensurable across venues; no magnitudes, no ratios.

**Standing analysis constraints:** deletion is an outcome, recorded distinctly from fetch failure; note display is an **interval with a start and a possible end**, never a boolean flag — the schema must store both; no propagation-direction claims, since without archive access the order of appearance across venues is unknowable.

## 8. Implementation plan

Python end to end against one SQLite database. **Collection starts before the pipeline is finished** — this inverts the usual order deliberately. Data not collected in August cannot be collected in February; code can be written any time. X changed its entire pricing model in February 2026, so continued access is not a safe assumption.

Phase boundaries are order, not deadlines. Week labels in any derived plan count periods since project start.

### Phase 0 — Resolve access (now, days not weeks)

- Buy ~\$5 of X API credits. Test two endpoints: is `Counts: All` callable on pay-per-usage, and does post lookup by ID return posts older than 7 days? Both materially change the budget and the design.
- Re-run the Community Notes audit against a clean download to resolve two data-quality caveats: the missing `latestNonNMRStatus` column, and 210,708 notes (7.2%) with no status-history row.
- Write the resulting decisions-log entries. **Checkpoint:** the pending design decision is resolvable.

### Phase 1 — Collection running (August)

- Community Notes ingestion: scheduled download, parse, upsert into SQLite, run logging, survives network failure. Capture the first-CRH timestamp explicitly and test that it is distinct from the authoring timestamp.
- Cohort assembly: define and document the selection criteria for which noted posts enter the tracked set. **This is a sampling decision with bias consequences and gets its own log entry the day it is set.**
- X lookup client: batched ID hydration, credit accounting against a hard spending limit, dense-then-sparse re-fetch scheduling, `deleted` recorded distinctly from `fetch_failed`.
- ClaimReview corpus via the Google Fact Check Tools API; normalize publisher verdict vocabularies to a shared scale and document the mapping.
- **Checkpoint:** collection running unattended, database growing daily, spend tracking against budget.

### Phase 2 — Matching pipeline (late August → September)

- Claim extraction v1; log extraction method per claim so later upgrades stay comparable.
- Embeddings and FAISS retrieval, claim-to-fact-check and claim-to-claim.
- NLI verification stage; wire the full pipeline as one command over any date range.
- Informal skim of a few hundred matches to catch gross failure modes before formal validation.
- **Checkpoint:** one command produces matches from raw posts.

### Phase 3 — Validation gate (September → October)

- Media-note bootstrap to pre-tune clustering thresholds.
- Build the labeling tool and rubric; label 300+ stratified pairs; measure precision and recall.
- Tune to ≥90% precision, then freeze the configuration and record it in the log.
- **Checkpoint:** validated pipeline at ≥90% precision, frozen config, collection still running.

### Phase 4 — Analysis (October → January, ~3–5 hrs/week)

- **October:** trajectory tables; treated/control cohort construction; descriptive comparison.
- **November:** effect estimation and valence moderation.
- **December:** resurfacing analysis — cluster claim variants, measure reappearance rate.
- **January:** robustness — rerun key results at a stricter match threshold to show findings are not matcher artifacts.

> **Phase 4 exit is the Telegram decision point.** The trigger is a milestone, not a date: when effect estimation, valence moderation, and resurfacing analysis are done, robustness has run against the frozen config, and no further X-leg data-science work is planned — assess then, with evidence, and write the entry that week either way.
>
> Weigh four things at that moment: how much time actually remains before the deadline, measured rather than projected; whether a second hand-labeled evaluation set is affordable in it; whether the asymmetry, unit-of-circulation, and cross-platform identification problems have workable answers by then; and what the project has actually become, including changes not foreseen now.
>
> **Decision rule:** if the remaining time cannot absorb the ingestion adapter, a second evaluation set, collection, *and* analysis, the answer is no and Telegram becomes separately published follow-on work. "No" is a good outcome — the X leg is a complete paper alone. What is not acceptable is letting the deferral resolve itself through silence.
>
> The month labels above are order, not deadlines; if Phase 4 finishes earlier or later, the trigger moves with it.

### Phase 5 — Writing (January → March)

- **January:** outline; methods and limitations first, while technical details are fresh.
- **February:** findings and discussion; figures; full draft.
- **March:** revision, repository cleanup, benchmark release. Done by end of March 2027.

### Standing practices

- Every editorial or modeling choice gets a dated decisions-log entry the day it is made, first person where it is about me, PENDING never backfilled.
- All code in Git from day one; schema and pipeline config are versioned files.
- Weekly dated backup of the SQLite database; raw collected data cannot be regenerated.
- Hard spending limit configured in the X developer console, not just intended.

## 9. Known limitations (own these upfront)

- X is not representative of the general population.
- Engagement on a post is a crude proxy for a claim circulating; it is what is affordable, not what is ideal.
- The treated/control comparison assumes published and unpublished notes differ meaningfully only in publication. They plausibly differ in claim obviousness and rater consensus too. This is the design's weakest joint and the paper must argue it explicitly rather than assert it.
- Tracked posts are a selected subset chosen under a budget constraint; the selection rule is documented but is still a selection.
- Claims reaching two venues are plausibly the largest and most viral, so cross-venue findings generalize to high-salience claims only.
- Without archive access, no claim about propagation direction between venues is possible.
- Claim-matching errors propagate into every finding; the validation set bounds but does not eliminate this.
- Claims never corrected or noted are invisible to this design.
- The pipeline is not unbiased; it is transparently biased, with every editorial choice documented and auditable. That is the honest claim the paper makes.

## 10. Risks and mitigations

| Risk | Mitigation |
|---|---|
| **Platform access closes again** — this is the risk v1 did not list, and it is the one that materialized | Collection starts before the pipeline is finished; everything above ingestion is platform-agnostic; collected data is retained locally regardless of later access changes |
| Budget exhausted mid-collection | Hard spending limit in the developer console; cohort size sized to budget in advance; the \$5 access tests run before any commitment |
| Treated/control groups differ for reasons other than the correction | Named as the central threat to validity; argued explicitly in the paper; robustness checks on the slow-publish subsample where a genuine pre-window exists |
| Skipping or rushing validation | Precision target is a gate. No analysis runs until it is met. |
| Second venue doubles the work and lands nothing | Telegram is deferred and out of scope until Phase 4 exit, decided on measured evidence; the X leg is a complete paper alone |
| The deferred decision drifts and gets made by default through silence | The trigger is a defined milestone with a decision rule and a same-week write-up requirement, so "no" is an explicit outcome rather than an expiry |
| Scope creep into a third platform | The venue is X. Telegram is a deferred maybe. Four platforms have already been surveyed and rejected with written reasons. |
| School-year time crunch | Heavy engineering finished by October; later work is batch runs, analysis, and writing |
| Politically charged findings drawing methodological attack | Rigor, symmetry reporting, published benchmark, explicit limitations |

## 11. Deliverables

1. Research paper (methods, findings, limitations), completed February–March 2027.
2. Open-source pipeline repository with documentation, the decisions log, and the validation benchmark.
3. Collected dataset and analysis code, released to the extent platform terms allow. **Note:** X's terms govern redistribution of post content; determine what is releasable before promising it.

## 12. Presentation framing

The same project supports two emphases, controlled by the abstract and title:

- **Methods-first:** "An auditable claim-matching instrument for measuring correction effects across platforms" — now the favored framing, for the reasons in § 1.
- **Findings-first:** "What happens to a claim after it is publicly corrected" — the framing for general audiences.

A third framing is available and is genuinely novel: the access story itself. An independent researcher is now structurally barred from studying misinformation on the platforms where it matters most, while the platforms that remain open are open partly because they are unstudied. That observation is documented with dates and citations in the decisions log, and it motivates why a portable, auditable instrument is worth building at all.
