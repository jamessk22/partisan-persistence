# Starred opportunities — Slaughter et al. and Parekh et al.

> **Correction, 2026-09-25.** The ranking table below says the archived Reddit dumps are
> "already in hand." They are not: no Reddit data has been collected. Whether Pushshift-derived
> archives may be used at all is open — rejected in the decisions log on 2026-07-26 and reopened
> as PENDING on 2026-09-25. The "Why They Link" paper flagged below as a must-read is now tracked
> in `START-HERE.md` (open item 4) and `reading-list.md` (Tier 1B). Nothing else here is edited.
>
> **Update, 2026-09-27.** Arctic Shift is approved and O2 is adopted as the direction (see the
> 2026-09-27 entries in `decisions-log.md`). "Why They Link" is now R1 kill criterion 4. The
> first extract (r/politics, Sept–Dec 2016) was downloaded on 2026-09-27.

Compiled 2026-08-11 from James's annotated PDFs of the two Tier 1 papers. Ten star marks were
found. They collapse into **seven distinct opportunities**, because several stars sit on adjacent
sentences describing the same gap.

For each: what the authors actually said, what has been published since, and whether the gap is
still open. The ranking at the end is by **implementability for a solo researcher with no
institutional affiliation** — not by how interesting the question is. Those are different
orderings and the difference matters.

**Citation confidence** follows `reading-list.md`: **[V]** every field verified, **[V-partial]**
link/title verified but authors or venue from memory, **[K]** from background knowledge only.
Most entries below are **[V-partial]** — they came out of search results, and the titles and
links were surfaced, but author lists were not individually checked. Confirm before citing.

---

## The stars, as marked

**Paper 1 — Slaughter et al., PNAS 2025.** Both stars are on p. 7, adjacent sentences in the
limitations paragraph:

> ★1 "…we cannot estimate the coverage of the Community Notes program (i.e., how many misleading
> posts on X do or do not received a note) or what the effectiveness of notes might be on the
> broader population of posts without notes."
>
> ★2 "Such analysis is inherently challenging as it requires both access to all posts on the
> platform and a scalable method for identifying misleading posts."

**Paper 2 — Parekh et al., WebSci 2020.** Eight stars:

> ★3 (p. 4) "We believe that while refining our typology is a promising direction for future work,
> the moderate level of agreement is not uncommon for highly subjective annotation tasks."
> (Cohen's κ = 0.62.)
>
> ★4 (p. 5) "It highlights the challenge of developing a more refined typology, which can be a
> subject of future research."
>
> ★5 (p. 10) "Future research could parse these explanations with data that captures changes in
> score over time."
>
> ★6 (p. 10) "Parsing these explanations requires a more intricate study design using timestamps
> of scores and control/comparison cases selected specifically to test these inferences…"
>
> ★7 (p. 10) "…real-time data collection would also enable us to examine the dynamics of posting
> and scores as well as deleted posts."
>
> ★8 (p. 10) "Second, our study focused exclusively on rooms related to U.S. politics… it limits
> generalizability."
>
> ★9 (p. 10) "…such as the examination of counterfactual snopes—un-snoped posts that also spread
> misinformation or solicit facts."
>
> ★10 (p. 10) "Further research on the topic of discussion-based truth seeking/verification would
> benefit from computational machinery for modeling and detecting the turns in such a discussion."

Grouping: ★1+★2 → **O1**. ★3+★4 → **O2**. ★5+★7 → **O3**. ★6 → **O4**. ★9 → **O5**. ★8 → **O6**.
★10 → **O7**.

---

## O1 — Coverage: the denominator problem

**The gap.** Nobody knows what fraction of misleading posts get a note, because that requires
(a) the full population of posts and (b) an automated way to say which are misleading.

**What has happened since.** The numerator side has been measured repeatedly. Within the
population of posts that already had a note *proposed*, roughly 13.5% ever reached helpful status
(Jan 2021 – Jan 2025), and a widely cited figure holds that ~74% of misleading posts with an
accurate note available never had it shown. Those are conditional on a note existing, so they
describe the funnel, not the coverage rate.

The closest thing to a denominator estimate is Amarasinghe et al., *"Uncertainty-Aware Estimation
of Mis/Disinformation Prevalence on Social Media"* (arXiv:2603.11058, March 2026) **[V]** — six
platforms, four EU countries, professional fact-checker annotation, with confidence intervals for
sampling, annotation, and keyword-retrieval uncertainty. Read this one. Its headline result is
that **keyword-based retrieval uncertainty can exceed sampling variability**, which reshapes the
gap: the hard part is no longer "read every post," it is that any sample you draw carries a
selection error you have to quantify rather than assume away.

The identification half has a benchmark literature — CLEF CheckThat! check-worthiness subtasks,
and *MultiCW* (arXiv:2602.16298) **[V-partial]** as a recent large balanced benchmark. Detectors
exist; nobody has used one to produce a platform prevalence estimate with error bars.

**Verdict: open, and the most valuable of the seven.** But it is open in a specific reframed form:
*prevalence estimation from an imperfect classifier over a defensible sample*, which is a solved
statistical problem (quantification learning) applied to an unsolved measurement problem. Note
also what closed: on X, the "access to all posts" half is unavailable to you at any price. This
question is only executable on a platform whose full corpus you can actually obtain.

---

## O2 — Automating the snoping typology

**The gap.** Parekh's six categories were hand-coded, κ = 0.62, and both stars say the typology
needs refinement. They also say, at the very end of the paper, that they labeled manually
"lacking readily-available computational systems."

**What has happened since.** The nearest work is *"Why They Link: An Intent Taxonomy for Including
Hyperlinks in Social Posts"* (arXiv:2601.17601, Jan 2026) **[V-partial]** — a hyperlink-intent
taxonomy built from crowdsourced annotation plus LLM assistance. It is not fact-check specific,
but it is the same task shape, and it is six months old. **Read it before committing to anything
here.** Stance detection (SDQC: support / deny / question / comment) covers a coarse version of
the same distinction and is thoroughly worked.

What I could not find is a classifier that predicts the *function* of a fact-check citation within
a conversation — correction vs. evidence-supply vs. requested-source vs. ornamental.

**Verdict: open, with one recent paper close enough that it could be either your foundation or
your scoop.** This is the one that best fits an instrument-primary framing: the rubric, the
category definitions, and a human agreement ceiling (κ = 0.62) are all published, which hands you
a ground-truth definition and an honest evaluation story. "Human agreement is 0.62, so here is
what that ceiling means for automation" is a real result, including if the model underperforms.

---

## O3 — Score dynamics over time, and real-time collection

**The gap.** Archived Reddit data gives you the score at collection time, not its trajectory.
Parekh could see outcomes, not how they unfolded, and could not see deleted posts.

**What has happened since.** Nothing that does this for corrections. Vote-momentum effects are old
news (Muchnik, Aral & Taylor 2013) **[K]**, and thread-growth structure has been modeled, but a
correction-specific score trajectory dataset does not appear to exist.

**Two hard obstacles, both structural.** Reddit deliberately fuzzes vote counts, so even
prospective polling gives you a noisy signal rather than a true count — you would have to
characterize that noise before it means anything. And prospective collection means months of
calendar before you have any data at all, on a platform this project formally closed.

**Verdict: open because it is expensive, not because it is hard.** That is the worst kind of open.

---

## O4 — Causal design: timestamps plus selected controls

**The gap.** Why do people stop posting after a correction? Parekh says answering it needs score
timestamps and purpose-built comparison cases.

**What has happened since.** A great deal, on X rather than Reddit. Synthetic control (Slaughter
et al. themselves), difference-in-differences (Chuai et al.), *CITRUS* / counterfactual engagement
modeling (arXiv:2505.19355, AAAI 2026) **[V-partial]**, counterfactual neural temporal point
processes (arXiv:2210.07518) **[V-partial]**, and — closest to Parekh's actual question —
*"Corrective or Backfire: Characterizing and Predicting User Response to Social Correction"*
(arXiv:2403.04852) **[V-partial]**.

**Verdict: substantially addressed methodologically.** The methods now exist and are standard.
Applying them to Reddit thread survival would be a port, not an invention.

---

## O5 — Counterfactual un-snoped posts

**The gap.** Compare threads containing misinformation that *received* a correction against
threads containing misinformation that did not.

**What has happened since.** On X, synthetic control does exactly this, and Slaughter's donor pool
(note proposed, never published) is a version of it. On Reddit, *"Engagement with fact-checked
posts on Reddit"* (PNAS Nexus 2023) **[V-partial]** compares fact-checked to non-fact-checked
conversations across ~29k conversations and 9.8M comments — closer to this than anything else, and
you should read it before assuming the gap is open.

**The dependency worth seeing.** To find misinformation-containing threads with *no* correction,
you must detect misinformation without using the correction as your signal. That is O1's
instrument. **O5 cannot be built before O1 or O2 exists** — which is the same instrument showing up
for the third time.

**Verdict: open on Reddit, but downstream of an instrument you do not have yet.**

---

## O6 — Generalization beyond U.S. politics

**The gap.** Everything in Parekh is r/politics, r/The_Donald, r/hillaryclinton. The authors
suggest health fora.

**What has happened since.** Plenty of health-misinformation Reddit work (COVID, obesity,
vaccines), and cross-domain engagement studies. But nobody appears to have run Parekh's specific
appreciation-plus-survival scheme in a non-political domain.

**Verdict: open, and almost certainly the easiest thing on this list to execute.** It is also a
replication, and replications are hard to place as a primary contribution. Its real use is as a
**generalization test attached to something else** — if you build the O2 classifier, showing it
transfers from political to health subreddits is a strong second results section and costs you one
extra evaluation set.

---

## O7 — Modeling turns in discussion-based verification

**The gap.** Computational machinery for detecting the moves in a collaborative verification
conversation.

**What has happened since.** This is now a mature subfield. Discourse-aware sequential stance
classifiers, RumourEval, conversation-structure GCNs with temporal dynamics for joint
stance-and-veracity prediction, stance-conditioned rumour verification (2025), and LLM
reinforcement-tuning approaches (arXiv:2406.02143) **[V-partial]**.

**Verdict: largely closed as a task.** Established benchmarks, published baselines, active groups.
Entering here means beating tuned systems on their own benchmarks, alone, without lab compute.
Do not.

---

## Ranking by implementability

Scored on data access (can you legally get it, today), labeling burden, compute, calendar, and
whether one person can evaluate the result. **Higher = more accessible to actually complete.**
Novelty is listed separately so you can see the trade explicitly — it is not part of the ranking.

| # | Opportunity | Data access | Labels | Compute | Calendar | Novelty | Verdict |
|---|---|---|---|---|---|---|---|
| **1** | **O2 — automate the snoping typology** | Archived dumps, already in hand | You build ~500–1000; **published rubric and κ ceiling** | Fine-tune a small encoder, or prompt + eval | Weeks | High-ish; one close 2026 paper | **Best fit.** Instrument-primary, ML-shaped, evaluable solo |
| **2** | **O6 — port the scheme to a non-political domain** | Same dumps | Small; reuse codebook | Trivial (survival analysis) | Days–weeks | Low (replication) | Best used as O2's generalization section, not alone |
| **3** | **O5 — counterfactual un-corrected threads** | Same dumps | Inherits O2's | Matching / embeddings | Weeks after O2 | Medium–high | **Blocked on O2.** Natural second paper |
| **4** | **O1 — coverage / prevalence with error bars** | **Impossible on X**; feasible on a corpus you fully hold | Needs a labeled sample *and* classifier error rates | Moderate | Months | **Highest** | Highest value, only executable where the denominator exists |
| **5** | **O7 — conversational verification turns** | Public benchmarks, easy | Already labeled | Moderate–high | Weeks | Low — crowded | Well-defended field; skip |
| **6** | **O4 — causal design for thread death** | Needs vote timestamps that archives lack | — | Moderate | Months | Low — methods now standard | A port of existing methods |
| **7** | **O3 — real-time score trajectories** | Prospective collection only, on a closed platform | — | Low | **Months before any data** | Medium | Expensive, not hard. Worst shape |

---

## What this actually says

**Three of the seven are the same instrument.** O1, O2, and O5 all reduce to: *given a post, decide
computationally what role it plays with respect to a factual claim.* Slaughter et al. named it as
the missing capability that blocked their coverage estimate; Parekh et al. named it twice, as a
typology they could not refine and as labeling they had to do by hand. **Two independent papers,
five years and two platforms apart, stopped at the same wall.** That is a much stronger argument
for building the instrument than either paper alone.

**The ordering inverts the obvious one.** O1 is the most valuable gap and ranks fourth, purely on
data access. O2 is less headline-worthy and ranks first, because it is the only one where you can
obtain the data, define ground truth from a published rubric, and evaluate the result by yourself
inside a semester. Given the criteria doc's rule that ground truth is usually the binding
constraint, that is the deciding factor and not a consolation prize.

**Two things to check before any of this is real:**

1. **Read arXiv:2601.17601 ("Why They Link").** If it already does fact-check-citation intent well,
   O2's shape changes and the ranking moves. Six-month-old work in your exact task shape is not
   something to plan around from an abstract.
2. **The Reddit question is not settled in the repo.** `CLAUDE.md` says Reddit is closed on policy
   grounds. Five of these seven opportunities are Reddit-based, and the 2026-08-06 session has you
   leaning toward Arctic Shift being acceptable. **That reversal has no entry in the decisions
   log.** Per hard rule 2 it needs one — either a decision or an explicit `PENDING / NOT DECIDED`
   — before work gets scheduled against anything above.

---

## Sources

- Slaughter, Peytavin, Ugander & Saveski, "Community notes reduce engagement with and diffusion of false information online," *PNAS* 122(38), 2025. <https://www.pnas.org/doi/10.1073/pnas.2503413122>
- Parekh, Margolin & Ruths, "Comparing Audience Appreciation to Fact-Checking Across Political Communities on Reddit," *WebSci '20*. <https://dl.acm.org/doi/fullHtml/10.1145/3394231.3397904>
- Amarasinghe et al., "Uncertainty-Aware Estimation of Mis/Disinformation Prevalence on Social Media," arXiv:2603.11058. <https://arxiv.org/abs/2603.11058>
- "Why They Link: An Intent Taxonomy for Including Hyperlinks in Social Posts," arXiv:2601.17601. <https://arxiv.org/html/2601.17601>
- "MultiCW: A Large-Scale Balanced Benchmark Dataset for Training Robust Check-Worthiness Detection Models," arXiv:2602.16298. <https://arxiv.org/pdf/2602.16298>
- "Corrective or Backfire: Characterizing and Predicting User Response to Social Correction," arXiv:2403.04852. <https://arxiv.org/pdf/2403.04852>
- "Estimating Online Influence Needs Causal Modeling! Counterfactual Analysis of Social Media Engagement," arXiv:2505.19355. <https://arxiv.org/abs/2505.19355>
- "Engagement with fact-checked posts on Reddit," *PNAS Nexus* 2(3), 2023. <https://academic.oup.com/pnasnexus/article/2/3/pgad018/7008465>
- "Angry but Accurate: Detecting and Profiling the Counter-Misinformation Ecosystem on Twitter," arXiv:2607.02900. <https://arxiv.org/pdf/2607.02900>
- "Reinforcement Tuning for Detecting Stances and Debunking Rumors Jointly with Large Language Models," arXiv:2406.02143. <https://arxiv.org/pdf/2406.02143>
- "Did the Roll-Out of Community Notes Reduce Engagement With Misinformation on X/Twitter?" arXiv:2307.07960. <https://arxiv.org/pdf/2307.07960>
- "Can Community Notes Replace Professional Fact-Checkers?" arXiv:2502.14132. <https://arxiv.org/pdf/2502.14132>
