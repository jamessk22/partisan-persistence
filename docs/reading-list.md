# Reading list — Partisan Persistence

Assembled 2026-07-28, during the project reassessment. **Revised 2026-08-06**, after James read
Slaughter et al. and most of Parekh et al., moved away from the Community Notes angle, and
clarified that the intended contribution is CS / data science / ML rather than political science.
**Revised 2026-09-25**: added the sources behind `direction.md`, and corrected two citations.
**Revised 2026-10-13**: added the "Snoping and citation function" group from
`prior-work/scan-2026-10-13.md`. **Restructured 2026-10-13** for the direction adopted on
2026-09-27: reordered by work item (R1 → related work → R2 → R3 → R4 → release), added sections
for the work that had no reading behind it, and moved sources that served only the X design or
the claim-matching stack to the bottom. No entry was removed.

Ordered by **when to read it**, not by topic.

## How to use this

The research question is adopted (decisions log, 2026-09-27), so this list no longer exists to
help draft one. It is ordered by the work item each source serves. Read a section before
starting the work it is attached to, not all at once.

| § | Read before | Why |
|---|---|---|
| 1 | **Now — R1** | Kill criterion 4 and the codebook. Week-03 Block 2 |
| 2 | Writing related work | Where part (a) sits, and what a reviewer will compare it to |
| 3 | **R2** — corpus | What Reddit archives do and do not contain |
| 4 | **R3** — classifier and validation gate | Agreement, models, LLMs as annotators, drift. Also the thresholds in the 2026-09-28 PENDING |
| 5 | **R4** — part (b) | Inductive coding and clustering |
| 6 | Releasing the dataset | Documentation standards and release templates |
| 7 | Background | Why the question matters. Not needed for any work item |
| 8 | Only if the direction changes | X fallback (8A) and the superseded claim-matching stack (8B) |

Sections 1 and 4 are the ones that change what you build. Sections 7 and 8 can wait
indefinitely.

**Who added what.** Entries in §3–§6 marked *(added 2026-10-13)* were found and verified by
Claude; James has not read them. Notes on why each one matters are Claude's suggestions, not
decisions.

### Old section names

The decisions log is never rewritten, and older entries point at section names from before the
restructure. They map here:

| Old name | Now |
|---|---|
| Tier 1 #1 (Slaughter et al.) | §8A |
| Tier 1 #2 (Parekh et al.) | §1 |
| Tier 1 #3 (PNAS Nexus pgad018) | §1 |
| Tier 1 #4–#6 (Cagé; Nyhan; Ecker) | §7 |
| Tier 1 #7 (TACL survey) | §7 |
| Tier 1B | §1 (unread, load-bearing) and §2 (everything else) |
| Tier 2, "Community Notes / crowdsourced checking" | §8A |
| Tier 2, "Reddit as a venue" | §2 |
| Tier 2, "Spread, polarization, community structure" | §7 |
| Tier 2, "Claim-level and cross-platform circulation" | §8B |
| Tier 2B | §7, except "Reddit archive precedent" (§3) |
| Tier 2C | §8B. Its framing paragraph on methods gaps is kept at the top of §2 |
| Tier 3, "Claim matching", "Ideology and community inference" | §8B |
| Tier 3, "Data sources" | §3 (Arctic Shift, Academic Torrents) and §8B (Google Fact Check Tools) |

### Citation confidence

- **[V]** — **every field** (authors, title, venue, year, link) surfaced and verified in search.
- **[V-partial]** — link and title verified; **author or venue supplied from memory and not
  checked.** Treat as unverified until you confirm it.
- **[K]** — entirely from Claude's background knowledge. **Confirm before it goes in a
  bibliography.** Author/year/venue may be off.

> **Why this got stricter, 2026-07-28.** The original version of this file attributed the PNAS
> paper in §8A to "Chuai et al." and marked it **[V]**. The link and title were verified; the
> author name was supplied from memory and was wrong — the paper is Slaughter et al., and Chuai
> is a different researcher whose separate Community Notes work that paper cites. James caught
> it. The tag was applied to the whole entry when only part of it had been checked, so **[V]**
> now means every field was verified, not just the one that was easy to check.

### Access

No institutional affiliation, so open-access status matters. arXiv, PMC, PNAS open articles,
ACL Anthology, and HKS Misinformation Review are free. Paywalled items are flagged; check school
library access or email the author — authors send PDFs on request and almost always say yes.

---

## 1 — Now: R1

Week-03 Block 2. These decide kill criterion 4 and produce `docs/pilot/codebook.md`, which every
later R1 block depends on. **Stop R1 early** if either of the first two papers already classifies
fact-check-citation function at scale (week-03, "How to use this plan").

### Parekh, D., Margolin, D., & Ruths, D. "Comparing Audience Appreciation to Fact-Checking Across Political Communities on Reddit." *Proceedings of the 12th ACM Conference on Web Science (WebSci '20)*, 2020. **[V]** *(full author list read from the paper, 2026-08-17 — see `direction.md`)*
<https://dl.acm.org/doi/10.1145/3394231.3397904> · likely paywalled, check for author preprint

**The base paper.** `direction.md` has the key numbers. Read 2026-08 for the findings; read it
again now for the codebook (Block 2.3).

Extract, in your own words, into `docs/pilot/codebook.md`: the six categories; the cascade order
(which label wins when two apply); the exact definition of a snope and of its target; whether
top-level link posts count; and **which of 8,084 / 1,044 / 225 is r/politics**. Also note how the
100 double-coded items were chosen, since the 0.62 κ that the whole instrument is measured
against comes from them.

### "Engagement with fact-checked posts on Reddit." *PNAS Nexus* 2(3): pgad018, 2023. **[V]**
<https://academic.oup.com/pnasnexus/article/2/3/pgad018/7008465> · open

**Unread, and half of kill criterion 4.** It collected all Reddit fact-check links 2016–2018,
which already narrowed the scale claim in `direction.md` to "nobody has done twenty years, and
nobody has classified function."

Extract into `docs/prior-work/pgad018.md`, using the five Block 2.2 questions: data and how they
found the links; whether they classify *function* or only presence and spread; their categories
and whether any map onto Parekh's six; manual or automated, and with what reported performance;
and what part (a) would have to do differently to still be new. End with **Criterion 4: met / not
met**.

### "Why They Link: An Intent Taxonomy for Including Hyperlinks in Social Posts." arXiv:2601.17601, Jan 2026. **[V-partial]**
<https://arxiv.org/html/2601.17601>

**Unread, and the other half of kill criterion 4.** Nearest work to part (a) found by the
starred-opportunities review (O2). *Summarized by Claude 2026-09-30, not yet read by James:*
Twitter only, a general link-intent taxonomy, no fact-check category, no classifier. Does not
appear to trigger kill criterion 4 — confirm by reading it. Same five questions, into
`docs/prior-work/why-they-link.md`.

### Pilarski, M., Solovev, K., & Pröllochs, N. "Community Notes vs. Snoping: How the Crowd Selects Fact-Checking Targets on Social Media." *ICWSM*. arXiv:2305.09519 **[V-partial]** *(year not checked)*
<https://arxiv.org/abs/2305.09519> · <https://ojs.aaai.org/index.php/ICWSM/article/view/31387>

52,505 snopes on Twitter. **Full text owed.** The 2026-10-13 scan judged it from the abstract
only. If they label snope function, this is the closest prior work found, and it would bear on
part (a) the same way criterion 4 does. *Claude's suggestion, not logged:* read it alongside the
two papers above, since a hit here matters as much as a hit there. Criterion 4 as written names
only those two.

### For Block 6 (zero-shot κ): Artstein & Poesio, §2–§3 only — full entry in §4

Block 6 computes Cohen's κ between a model and your labels. Read the sections on κ versus
π and α, and on what "chance agreement" assumes, before you report a number you will have to
defend. About 30 minutes.

---

## 2 — Before writing related work

Where part (a) sits. The differentiator in `direction.md` is *function classification of
fact-check citations, on threaded scored discussions, across twenty years*. Each group below is
the nearest work on one of those three axes, and each is what a reviewer will compare the paper
to.

> **Why methods gaps survive a crowded field** (from the 2026-08-06 revision). A methods
> contribution is judged differently from a finding: an instrument can be valuable even when
> applied to a well-studied question, because the contribution is the capability, not the
> result. Parekh, Margolin & Ruths said in print that they labeled by hand for lack of
> computational tooling. That is a missing instrument, stated by the authors, and methods gaps do
> not close just because the surrounding findings are crowded.

### Snoping on Twitter — same raw material, no function labels

From `prior-work/scan-2026-10-13.md`. None of these classifies snope *function*. Pilarski et al.
is in §1.

- Vo, N., & Lee, K. "The Rise of Guardians: Fact-checking URL Recommendation to Combat Fake News."
  arXiv:1806.07516 **[V-partial]** *(venue not checked)* — <https://arxiv.org/abs/1806.07516>.
  225,068 tweets with fact-check links from six sites, 2016–17. **Counts every fact-check reply as
  a correction** — the assumption Parekh's 15–33% correction share calls into question.
- Vo, N., & Lee, K. "Learning from Fact-checkers: Analysis and Generation of Fact-checking
  Language." *SIGIR*, 2019. arXiv:1910.02202 **[V]** — <https://dl.acm.org/doi/10.1145/3331184.3331248>
- Hannak, A., et al. "Get Back! You Don't Know Me Like That: The Social Mediation of Fact Checking
  Interventions in Twitter Conversations." *ICWSM*. **[V-partial]** *(co-authors and year not
  checked)* — <https://ojs.aaai.org/index.php/ICWSM/article/view/14555>. The original snoping study.
- Margolin, D., Hannak, A., & Weber, I. "Political Fact-Checking on Twitter: When Do Corrections
  Have an Effect?" **[V-partial]** *(venue and year not checked)* —
  <https://www.researchgate.net/publication/319499937_Political_Fact-Checking_on_Twitter_When_Do_Corrections_Have_an_Effect>.
  Margolin is a Parekh co-author.

### Citation function — the closest method, from scientometrics

Snope function is citation function moved from papers to conversations. These also bear on the
stack question (`START-HERE.md`, open item 6).

- Cohan, A., et al. "Structural Scaffolds for Citation Intent Classification in Scientific
  Publications." arXiv:1904.01608 **[V-partial]** — <https://arxiv.org/abs/1904.01608>. SciCite.
- Koloveas, P., Chatzopoulos, S., Vergoulis, T., & Tryfonopoulos, C. "Can LLMs Predict Citation
  Intent? An Experimental Analysis of In-context Learning and Fine-tuning on Open LLMs."
  arXiv:2502.14561 **[V-partial]** *(venue not checked)* — <https://arxiv.org/abs/2502.14561>.
  Fine-tuned vs in-context. Also in §4.

### Response classification on social media — the closest ML neighbours

- Lee, Tian, Brillantes, Mihăiță & Rizoiu. "Long Live Fine-Tuning: Task-Specific Transformers
  Outperform Zero-Shot LLMs for Misinformation Response Classification on Reddit."
  arXiv:2606.04274, 2026. **[V-partial]** — <https://arxiv.org/abs/2606.04274>. Read 2026-08-17;
  different construct (stance toward a claim), usable baseline, and the template for R3's
  fine-tuned vs zero-shot comparison.
- "Corrective or Backfire: Characterizing and Predicting User Response to Social Correction."
  *ACM WebSci 2024*. DOI 10.1145/3614419.3644004 · arXiv:2403.04852 **[V-partial]**. 55,549
  triples. Unread; `direction.md` lists it with the load-bearing papers.
- "Characterizing and Predicting Social Correction on Twitter." arXiv:2303.08889 **[V-partial]**.
  690,047 pairs. The paper behind the reviewer question "why is 2,125 Reddit items interesting
  beside this?"
- Micallef, N., He, B., Kumar, S., Ahamad, M., & Memon, N. "The Role of the Crowd in Countering
  Misinformation: A Case Study of the COVID-19 Infodemic." arXiv:2011.05773 **[V-partial]**
  *(venue not checked)* — <https://arxiv.org/abs/2011.05773>. Refutation classifier; code and data
  released.
- Achimescu, V., & Chachev, P. D. "Raising the Flag: Monitoring User Perceived Disinformation on
  Reddit." *Information* 12(1), 2021. **[V]** — <https://www.mdpi.com/2078-2489/12/1/4>. Reddit
  correction flags; κ = 0.63; a small baseline.
- "News Source Credibility Assessment: A Reddit Case Study" (CREDiBERT). arXiv:2402.10938 **[V]** —
  <https://arxiv.org/html/2402.10938v1>. A Reddit-specific encoder for source credibility.

### Counterspeech — the named neighbourhood

`direction.md`: part (a) is not a novel task type; it is a cousin of counterspeech strategy
classification. Position against these explicitly.

- "NLP for Counterspeech against Hate: A Survey and How-To Guide." arXiv:2403.20103 **[V-partial]**
- "A Taxonomy of Response Strategies to Toxic Online Content." arXiv:2509.09921 **[V-partial]**
- "Beyond ad hominem attacks: A typology of the discursive tactics used when objecting to news
  commentary on social media." *PLoS ONE*, 2025. DOI 10.1371/journal.pone.0328550 **[V-partial]**
  — <https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0328550>. **Unread; cites
  Parekh.** Check whether any tactic is "cite a fact-check."

### Reddit as a venue

- "Sub-Standards and Mal-Practices: Misinformation's Role in Insular, Polarized, and Toxic Interactions on Reddit." arXiv:2301.11486 **[V]** — <https://arxiv.org/pdf/2301.11486>. Right-leaning subreddits, unreliable-source comments, 32% toxicity difference.
- Corsi, G., & Seger, E. "Crowdsourcing the Mitigation of disinformation and misinformation: spontaneous community-based moderation on Reddit." *Online Social Networks and Media* 43, 2024. **[V-partial]** *(authors and volume added 2026-10-13 from a secondary summary)* — <https://www.sciencedirect.com/science/article/pii/S2468696424000168>. Longitudinal Reddit neighbour; no fact-checks.

### Scale context

- "Political Bias and Factualness in News Sharing Across more than 100,000 Online Communities."
  **[K]** — 550M Reddit links 2015–2019; closes Candidate 1.
- PNAS Nexus pgad018 — §1.

---

## 3 — Before R2: the corpus

R2 rebuilds the corpus at scale, and the corpus-scope decision (`START-HERE.md`, open item 5) has
to be made before January 5. These are about what the archive can and cannot tell you.

- Baumgartner, J., et al. "The Pushshift Reddit Dataset." *ICWSM*, 2020. **[V-partial]** —
  <https://ojs.aaai.org/index.php/ICWSM/article/download/7347/7201/10577>. The canonical citation
  for Reddit archives, and Parekh's data source. Read it for what the dataset does and does not
  contain, and for how it was collected (deleted and removed content in particular, which R1
  criterion 1b measures).
- Gaffney, D., & Matias, J. N. "Caveat emptor, computational social science: Large-scale missing
  data in a widely-published Reddit corpus." *PLoS ONE* 13(7): e0200162, 2018. **[V]** —
  <https://pmc.ncbi.nlm.nih.gov/articles/PMC6034852/> · open. *(added 2026-10-13)* Found that a
  Reddit corpus widely treated as complete was missing comments and submissions, unevenly across
  time and subreddits. **Directly relevant**: the 2026-09-29 entry found the browser tool silently
  dropping records, and a twenty-year scope makes uneven gaps a validity threat, not a nuisance.
- Ruths, D., & Pfeffer, J. "Social media for large studies of behavior." *Science* 346(6213):
  1063–1064, 2014. **[V]** — DOI 10.1126/science.346.6213.1063. *(added 2026-10-13)* Two pages on
  the methodological traps in platform data. Ruths is a Parekh co-author and one of the two
  people you emailed.
- Proferes, N., Jones, N., Gilbert, S., Fiesler, C., & Zimmer, M. "Studying Reddit: A Systematic
  Overview of Disciplines, Approaches, Methods, and Ethics." *Social Media + Society* 7, 2021.
  **[V-partial]** *(issue and DOI not checked)* —
  <https://doaj.org/article/4025614e04f94d9a9a94d5ccbef3aec8> · open. *(added 2026-10-13)* How
  Reddit research handles consent, identifiability, and quoting. Bears on the PENDING about
  usernames inside comment bodies (2026-09-29) and on what the released dataset may contain.

### Reddit archive precedent — for the legal/ethical judgment

*Section name kept: the 2026-09-25 and 2026-09-27 log entries cite it.*

- Baumgartner et al. (above). **100+ papers across disciplines** used it in its first four years.
- Still in active use in 2025–26 papers, e.g. "Quantifying correlations between information overload and fake news during COVID-19: a Reddit study with BERT" (arXiv:2601.00496), "Exploring Climate Change Discourse: Measurements and Analysis of Reddit Data" (arXiv:2412.01111), "Unveiling Scaling Laws in the Regulatory Functions of Reddit" (arXiv:2407.12063), "Classifying Conspiratorial Narratives At Scale" (arXiv:2404.00141). **[V-partial]**

  **Precedent is not permission.** These establish a disciplinary norm, not a legal safe harbor,
  and most predate Reddit's July 2026 takedown request to Academic Torrents. Treat this as
  evidence for a judgment you make and log, not as the judgment itself. *(The judgment was made
  and logged 2026-09-27: Arctic Shift approved.)*

### Data sources

- Arctic Shift API **[V]** — <https://github.com/ArthurHeitmann/arctic_shift/blob/master/api/README.md>.
  In use since 2026-09-27. The 2026-09-29 entry records the behaviour you probed (exclusive
  `after` and `before`).
- Academic Torrents Reddit bulk archive **[V]** — <https://academictorrents.com/details/85a5bd50e4c365f8df70240ffd4ecc7dec59912b>.
  Relevant only if the corpus scope becomes all of Reddit.

---

## 4 — Before R3: the classifier and the validation gate

R3 trains three arms (TF-IDF, fine-tuned encoder, zero-shot LLM) and reports model–human κ
beside the 0.62 human–human κ. The 2026-09-28 PENDING says the gate's three numbers are set
**before R3 runs**. The first group is what you need to set them.

### Agreement and noisy labels *(added 2026-10-13)*

- Artstein, R., & Poesio, M. "Inter-Coder Agreement for Computational Linguistics."
  *Computational Linguistics* 34(4): 555–596, 2008. **[V]** — <https://aclanthology.org/J08-4004/>
  · open. The standard reference on κ, π, and α: what each assumes about chance, how to interpret
  values, and the problems with fixed cut-offs. Needed to explain why 0.62 is a reference rather
  than a ceiling (log 2026-11-26) and to pick the gate's κ threshold. Sections 2–3 are also in §1 for R1 Block 6.
- Plank, B. "The 'Problem' of Human Label Variation: On Ground Truth in Data, Modeling and
  Evaluation." *EMNLP 2022*, pp. 10671–10682. **[V]** — <https://aclanthology.org/2022.emnlp-main.731>
  · open. Argues that disagreement between annotators is often signal, not error. Bears on
  `direction.md` risk 3 (2,025 of 2,125 items single-coded) and on whether a model far above
  0.62 is better than people or just matching one coder, which the 2026-09-28 entry already
  raises.

### Models *(added 2026-10-13)*

- Liu, Y., Ott, M., Goyal, N., Du, J., Joshi, M., Chen, D., Levy, O., Lewis, M., Zettlemoyer, L.,
  & Stoyanov, V. "RoBERTa: A Robustly Optimized BERT Pretraining Approach." arXiv:1907.11692,
  2019. **[V]** — <https://arxiv.org/abs/1907.11692>. The R3 encoder. Read the training-setup
  sections, not the benchmark tables.
- Sanh, V., Debut, L., Chaumond, J., & Wolf, T. "DistilBERT, a distilled version of BERT:
  smaller, faster, cheaper and lighter." arXiv:1910.01108, 2019. **[V-partial]** *(workshop venue
  not checked; cite as arXiv)* — <https://arxiv.org/abs/1910.01108>. The R3 starting model.
- Dodge, J., Ilharco, G., Schwartz, R., Farhadi, A., Hajishirzi, H., & Smith, N. "Fine-Tuning
  Pretrained Language Models: Weight Initializations, Data Orders, and Early Stopping."
  arXiv:2002.06305, 2020. **[V]** — <https://arxiv.org/abs/2002.06305>. With only the random seed
  changed, fine-tuning results vary a lot, and runs on small datasets often fail partway. With a
  few thousand labels this applies directly: report results over several seeds, not one.
- Gururangan, S., Marasović, A., Swayamdipta, S., Lo, K., Beltagy, I., Downey, D., & Smith, N. A.
  "Don't Stop Pretraining: Adapt Language Models to Domains and Tasks." *ACL 2020*,
  pp. 8342–8360. **[V]** — <https://aclanthology.org/2020.acl-main.740> · open. Continued
  pretraining on in-domain text (here, unlabeled Reddit comments, which you will have millions
  of) before fine-tuning. A cheap possible gain for the encoder arm.

### LLMs as annotators *(added 2026-10-13)*

The zero-shot arm, and R1 criterion 3. Read these as a group: the first is the optimistic
result, the rest are the corrections to it.

- Gilardi, F., Alizadeh, M., & Kubli, M. "ChatGPT outperforms crowd workers for text-annotation
  tasks." *PNAS*, 2023. **[V-partial]** *(volume and issue not checked)* — DOI
  10.1073/pnas.2305016120 · arXiv:2303.15056 · open.
- Ziems, C., Held, W., Shaikh, O., Chen, J., Zhang, Z., & Yang, D. "Can Large Language Models
  Transform Computational Social Science?" *Computational Linguistics* 50(1): 237–291, 2024.
  **[V]** — <https://aclanthology.org/2024.cl-1.8> · open. Benchmarks LLMs zero-shot across many
  social-science labeling tasks against fine-tuned models.
- Pangakis, N., Wolken, S., & Fasching, N. "Automated Annotation with Generative AI Requires
  Validation." arXiv:2306.00176, 2023. **[V]** — <https://arxiv.org/abs/2306.00176>. GPT-4 on 27
  tasks across 11 datasets: performance varies by task, so validate against human labels every
  time. The argument for running Block 6 at all.
- Törnberg, P. "Best Practices for Text Annotation with Large Language Models." *Sociologica*
  18(2), 2024. **[V]** — <https://sociologica.unibo.it/article/view/19461> · open. A checklist:
  freeze the prompt, record the model version, validate, report. Week-03 Block 6.1 already does
  most of it.
- Koloveas et al. (§2) — fine-tuned vs in-context on citation intent; the closest task.
- Lee et al., "Long Live Fine-Tuning" (§2) — fine-tuned beats zero-shot by 12 points on a
  comparable Reddit task.

### Drift across twenty years *(added 2026-10-13)*

- Luu, K., Khashabi, D., Gururangan, S., Mandyam, K., & Smith, N. A. "Time Waits for No One!
  Analysis and Challenges of Temporal Misalignment." *NAACL 2022*, pp. 5944–5958. **[V]** —
  <https://aclanthology.org/2022.naacl-main.435> · open. Measures how much a model trained on one
  period degrades on another, across several text domains. This is `direction.md` risk 4
  (a 2016-trained classifier applied to 2005–2025) put in numbers. Read it before choosing how
  many years outside 2016 to hand-label for the evaluation set.

---

## 5 — Before R4: part (b), the inductive typology

`direction.md` warns that LLMs are unreliable at inductive coding, and that embedding clusters
of short political comments tend to split by topic, not function (risk 2).

- "Concept Induction: Analyzing Unstructured Text with High-Level Concepts Using LLooM."
  arXiv:2404.12259 **[V-partial]** — an actual method for this, not a warning.
- "Exploring Inductive and Deductive Qualitative Coding With AI" (Penn State). **[K]** — find the
  citation before using it.
- "Data Plus Theory Equals Codebook: Leveraging LLMs for Human-AI Codebook Development." *JEDM*.
  **[K]** — find the citation before using it.
- Grootendorst, M. "BERTopic: Neural topic modeling with a class-based TF-IDF procedure."
  arXiv:2203.05794, 2022. **[V]** — <https://arxiv.org/abs/2203.05794>. *(added 2026-10-13)* The
  standard embed-then-cluster pipeline, and so **the baseline that risk 2 describes**: it is
  built to recover topics. Read it to know what part (b) has to beat, not as the method to use.
- Artstein & Poesio (§4). Part (b)'s claim is an agreement gain over 0.62, so it ends in the
  same statistics as R3.

---

## 6 — Releasing the dataset

The strongest surviving contribution is a dataset-and-benchmark paper (`direction.md`, "Revised
read"). The 2026-10-13 scan found nothing on the Hugging Face Hub that labels snope function.

- Gebru, T., Morgenstern, J., Vecchione, B., Wortman Vaughan, J., Wallach, H., Daumé III, H., &
  Crawford, K. "Datasheets for Datasets." *Communications of the ACM* 64(12): 86–92, 2021.
  **[V]** — <https://arxiv.org/abs/1803.09010> · open. *(added 2026-10-13)* The documentation
  template reviewers expect for a released dataset.
- Bender, E. M., & Friedman, B. "Data Statements for Natural Language Processing: Toward
  Mitigating System Bias and Enabling Better Science." *TACL* 6: 587–604, 2018. **[V]** — DOI
  10.1162/tacl_a_00041 · open. *(added 2026-10-13)* The NLP-specific version. Fits hard rule 5
  ("transparently biased"): it asks you to state who wrote the text and who labeled it.
- "TruthStance: An Annotated Dataset of Conversations on Truth Social." arXiv:2602.14406, 2026.
  **[V-partial]** *(authors not seen)* — <https://arxiv.org/abs/2602.14406>. Gold set plus LLM
  labels at scale; the release shape to copy.
- Micallef et al. (§2) — code and data released; another example of what to ship.

---

## 7 — Background: why the question matters

Not needed for any work item. Useful for the paper's introduction, the "why it might matter"
section of `direction.md`, and for knowing the field. Several were Tier 1 when the question was
still open.

### The belief-side literature

- Nyhan, B. "Why the backfire effect does not explain the durability of political misperceptions." *PNAS* 118(15): e1912440117, 2021. **[V-partial]** *(corrected 2026-09-25 from "117(27)"; volume 118 confirmed via the ADS record, issue number not separately checked)* — <https://www.pnas.org/doi/10.1073/pnas.1912440117> · open

  Corrections generally *do* move beliefs toward facts; backfire is rare. Misperceptions persist
  for other reasons. Your Jubilee observation was real, but the mechanism you first assumed for it
  is probably wrong. Relevant now because "most snopes are not corrections" is a different
  explanation again.

- Ecker, U. K. H., et al. "Corrections of political misinformation: no evidence for an effect of partisan worldview in a US convenience sample." *Philosophical Transactions of the Royal Society B* 376(1822), 2021. **[V]** — <https://royalsocietypublishing.org/rstb/article/376/1822/20200145/31526/Corrections-of-political-misinformation-no> · open via PMC

  Read after Nyhan, as the counterweight. The literature contains findings that retractions were
  ineffective for conservative participants when the misinformation was worldview-congruent, and
  findings like this one that fail to detect a worldview effect. Both are *experiments* —
  belief-side lab work — while platform data measures behaviour. That split is the trap the
  project fell into once already.

- Cagé, J., Gallo, N., Hengel, M., Henry, E., & Huang, Y. "Fact-Checking and Misinformation: Evidence from the Market Leader." CEPR DP20895 / SSRN, 2025–26. **[V]** — <https://cepr.org/publications/dp20895> · <https://papers.ssrn.com/sol3/Delivery.cfm/5868423.pdf?abstractid=5868423&mirid=1> · open

  Professional fact-checking at scale on Facebook, via an 18-month AFP partnership. ~8%
  circulation reduction, driven entirely by "False"-rated stories; users twice as likely to delete
  fact-checked posts. Contrast with Slaughter et al.'s 46% (§8A).

- "Misinformation and Its Correction," Ch. 8 in *Social Media and Democracy* (Cambridge). **[V]** — <https://www.cambridge.org/core/books/social-media-and-democracy/misinformation-and-its-correction/61FA7FD743784A723BA234533012E810>. Good consolidated overview; use it to find citations, not as a citation.
- "Countering Misinformation: Evidence, Knowledge Gaps, and Implications of Current Interventions." *European Psychologist* 28(3), 2023. **[V-partial]** — <https://econtent.hogrefe.com/doi/10.1027/1016-9040/a000492>. Read the knowledge-gaps section specifically.

### The field map

- Guo, Z., Schlichtkrull, M., & Vlachos, A. "A Survey on Automated Fact-Checking." *Transactions of the ACL (TACL)*, 2022. **[V-partial]** — <https://direct.mit.edu/tacl/article/doi/10.1162/tacl_a_00454/109469/A-Survey-on-Automated-Fact-Checking> · arXiv:2108.11896 · open · companion bibliography: <https://github.com/Cartus/Automated-Fact-Checking-Resources>

  The map of automated fact-checking: claim detection → evidence retrieval → claim verification.
  It was Tier 1 when the project's instrument was claim matching. **Snope-function
  classification sits outside that pipeline** — it is about what people *do* with a fact-check,
  not about producing one. Useful now for saying clearly what this project is not.

### Spread, polarization, community structure

- Vosoughi, S., Roy, D., & Aral, S. "The spread of true and false news online." *Science* 359(6380), 2018. **[K]** — the paper everyone cites. Know it well enough to say what it did *not* show.
- Cinelli, M., et al. "The echo chamber effect on social media." *PNAS* 118(9), 2021. **[K]**
- "Quantifying echo chamber effects in information spreading over political communication networks." *EPJ Data Science*, 2019. **[V]** — <https://link.springer.com/article/10.1140/epjds/s13688-019-0213-9>
- "Partisan asymmetries in exposure to misinformation." **[V]** — <https://pmc.ncbi.nlm.nih.gov/articles/PMC9484720/>
- Nikolov, D., et al. "Right and left, partisanship predicts (asymmetric) vulnerability to misinformation." *HKS Misinformation Review*. arXiv:2010.01462 **[V]** — open

### Coverage — how much misinformation is corrected at all

- Pennycook, G., Bear, A., Collins, E., & Rand, D. G. "The Implied Truth Effect: Attaching Warnings to a Subset of Fake News Headlines Increases Perceived Accuracy of Headlines Without Warnings." *Management Science*, 2020. **[V]** — [PDF](https://static1.squarespace.com/static/51ed234ae4b0867e2385d879/t/5e5ebaa3f840e43f8fe6ea5d/1583266468630/2020+Pennycook+et+al+-+Management+Science.pdf) · [SSRN](https://papers.ssrn.com/sol3/Delivery.cfm/SSRN_ID3433850_code2434952.pdf?abstractid=3035384&mirid=1). Labeling *some* false content makes *unlabeled* false content look more accurate.
- Allen, J., Arechar, A. A., Pennycook, G., & Rand, D. G. "Scaling up fact-checking using the wisdom of crowds." *Science Advances*, 2021. **[V-partial]** — <https://www.science.org/doi/10.1126/sciadv.abf4393>. The intellectual ancestor of Community Notes.
- "Measuring receptivity to misinformation at scale on a social media platform." *PNAS Nexus* 3(10), 2024. **[V-partial]** — <https://academic.oup.com/pnasnexus/article/3/10/pgae396/7754768>

### Other correction mechanisms

- "The global effectiveness of fact-checking: Evidence from simultaneous experiments in Argentina, Nigeria, South Africa, and the United Kingdom." *PNAS*, 2021. **[V-partial]** — <https://www.pnas.org/doi/10.1073/pnas.2104235118> · open
- "When are Fact-Checks Effective? An Experimental Study on the Inclusion of the Misinformation Source and the Source of Fact-Checks in 16 European Countries." *Mass Communication and Society*, 2024. **[V-partial]** — <https://www.tandfonline.com/doi/full/10.1080/15205436.2024.2321542>
- "You've been fact-checked! Examining the effectiveness of social media fact-checking against the spread of misinformation." **[V-partial]** — <https://www.sciencedirect.com/science/article/pii/S2772503023000506>
- "Misinformation Warning Labels: Twitter's Soft Moderation Effects on COVID-19 Vaccine Belief Echoes." arXiv:2104.00779 **[V-partial]**
- "Look who's watching: platform labels and user engagement on state-backed media outlets." arXiv:2107.06978 **[V-partial]**

### Prebunking / inoculation

Corrections act *after*; inoculation acts *before*. The boundary of the topic.

- "The Impact of Prebunking Interventions Against Misinformation on Discrimination Ability and Criterion: An IPD Network Meta-Analysis" (N = 30,530, 30 experiments). **[V-partial]** — <https://www.researchsquare.com/article/rs-6660774/v1>
- "A signal detection theory meta-analysis of psychological inoculation against misinformation" (33 experiments, N = 37,075). **[V-partial]** — <https://www.sciencedirect.com/science/article/pii/S2352250X25002076>
- "Prebunking misinformation techniques in social media feeds: Results from an Instagram field study" (375,597 users). *HKS Misinformation Review*. **[V-partial]** — open

### Platform access context

- TikTok granted researcher API access in March 2025; **Meta and YouTube did not respond** to comparable requests. **[V-partial]**
- Science Feedback consortium, first large-scale cross-platform disinformation prevalence measurement across six platforms, released Dec 2025 (data window Mar–Apr 2025). **[V-partial]**
- **Since early 2025, platforms have broadly retreated from fact-checking commitments**, cutting programs and staff. **[V-partial]** `direction.md` uses this as the secondary justification: knowing what people actually do with fact-checks matters more as the tools are withdrawn.

### Venues beyond Reddit and X

The platforms with the sharpest ideological boundaries have open research datasets, because they
are small enough that researchers built and released them. Relevant only if the corpus ever
leaves Reddit.

- "iDRAMA-Scored-2024: A Dataset of the Scored Social Media Platform from 2020 to 2023." arXiv:2405.10233 **[V-partial]**
- "A Large Open Dataset from the Parler Social Network." **[V-partial]** — see also "Temporal Analysis of Misinformation on Parler," arXiv:2306.13913, on a platform that *deliberately has no fact-checking* — a natural contrast case.
- "Truth Social Dataset." arXiv:2303.11240 **[V-partial]** — reportedly ~1 in 150 posts is an election-related rumor; communities described as ideologically insular.
- "Quantifying Political Partisanship for Cross-Platform Analyses." arXiv:2607.21842 **[V-partial]**
- Pew Research Center, "Key facts about the social media platform Gab," 2023. **[V-partial]**
- "Expert-led Debunking of Health Misinformation on TikTok." *Proc. CHI 2026.* **[V-partial]** — <https://dl.acm.org/doi/10.1145/3772318.3790857>
- "How effective are TikTok misinformation debunking videos?" *HKS Misinformation Review*. **[V-partial]** — open

---

## 8 — Only if the direction changes

Kept so nothing has to be re-found. **Do not plan from this section** while the snope-function
direction stands.

### 8A — X / Community Notes: the named fallback

Read these only if an R1 kill criterion leads to the X fallback (decisions log, 2026-09-27).

#### Slaughter, I., Peytavin, A., Ugander, J., & Saveski, M. "Community notes reduce engagement with and diffusion of false information online." *PNAS*, 18 Sept 2025. **[V]**
DOI 10.1073/pnas.2503413122 · <https://www.pnas.org/doi/10.1073/pnas.2503413122> · open via
[PMC12478135](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12478135/) · preprint
<https://arxiv.org/abs/2502.13322> (earlier title: "Community Notes *Moderate* Engagement…")
Information School, Univ. of Washington; Management Science & Engineering, Stanford; Statistics
& Data Science, Yale.

Read by James before 2026-08-06. It was the most important paper when the X design was the plan:
it is the result that design was built to produce. Key numbers: attached-note effects of 46.1%
reposts, 44.1% likes, 21.9% replies, 13.5% views, much smaller overall once pre-note activity is
accounted for; weaker for users close to the poster. James's own note — features were raw
empirical values with little post-processing, and the real modeling sat in predicting the
counterfactual trajectory — is in "Reading as an ML person" below.

**Read alongside it:** "Understanding the strengths and limitations of community-based responses
to misinformation," *PNAS*, DOI 10.1073/pnas.2524004122 **[V-partial]** —
<https://www.pnas.org/doi/10.1073/pnas.2524004122>. Appears to be a companion commentary.

#### Chuai, Y., and colleagues

A distinct body of work from the PNAS paper above, which cites it.

- Chuai, Y., et al. "Did the Roll-Out of Community Notes Reduce Engagement With Misinformation on X/Twitter?" arXiv:2307.07960 **[V-partial]** — <https://arxiv.org/abs/2307.07960> · also <https://orbilu.uni.lu/bitstream/10993/59462/1/3686967.pdf>. Platform-level rollout rather than individual noted posts. Read directly against Slaughter et al.
- Chuai, Y., et al. "Community-based fact-checking reduces the spread of misleading posts on social media." arXiv:2409.08781 **[V-partial]** — <https://arxiv.org/abs/2409.08781>
- Chuai, Y., et al. "Consensus Stability of Community Notes on X." *Proc. ACM Web Conference 2026*. arXiv:2601.14002 **[V-partial]** — <https://doi.org/10.1145/3774904.3792987>

#### Other Community Notes work

The volume of this section was itself a finding: it is what a crowded space looks like.

- "Can Community Notes Replace Professional Fact-Checkers?" arXiv:2502.14132 **[V-partial]** — <https://arxiv.org/pdf/2502.14132>
- "Community Fact-Checks Trigger Moral Outrage in Replies to Misleading Posts on Social Media." arXiv:2409.08829 **[V-partial]** — <https://arxiv.org/pdf/2409.08829>
- "Community notes increase trust in fact-checking on social media." **[V-partial]** — <https://pmc.ncbi.nlm.nih.gov/articles/PMC11212665/>. Outcome variable is trust, not engagement.
- "Community Notes are Vulnerable to Rater Bias and Manipulation." arXiv:2511.02615 **[V-partial]** — <https://arxiv.org/html/2511.02615>
- "Timeliness, Consensus, and Composition of the Crowd: Community Notes on X." arXiv:2510.12559 **[V-partial]** — <https://arxiv.org/pdf/2510.12559>. Compare against the audit's measured 0.3-day publication lag.
- "Request a Note: How the Request Function Shapes X's Community Notes System." *Proc. 2026 CHI Conference on Human Factors in Computing Systems.* arXiv:2509.09956 **[V-partial]** — <https://dl.acm.org/doi/10.1145/3772318.3790524> · preprint <https://arxiv.org/pdf/2509.09956> · <https://research.chalmers.se/publication/548591/file/548591_Fulltext.pdf>

  On `NoteRequests` — the table the audit flagged as a possible control pool. Read it for what
  the schema cannot tell you: **who** files requests and why, whether requesting is strategic or
  partisan, and how the request function changes what writers write about.

  Verified mechanics (X Help / Community Notes guide, 2026-07-28): anyone with a verified phone
  number can request, initially **5 requests/day**, with limits rising or falling based on whether
  past requests were judged useful; a post must reach **≥5 requests** to be surfaced to top
  writers. **Unverified:** whether the public table permits reconstructing per-post request
  counts, and whether the threshold has been stable over time.
- Bulovic, V., & Yasseri, T. Four-year Community Notes resource paper, 2021-01 to 2025-01. **[K]** — cited in `archive/community-notes-audit/community-notes-audit.md` §9; get the real citation from there.
- COMMUNITYNOTES (arXiv:2510.24810) and Chuai et al. (arXiv:2608.27526) — from `prior-work/scan-2026-10-13.md`; notes' sources, helpfulness prediction, effects on corrected accounts. **[V-partial]**

### 8B — Superseded: the claim-matching stack

Read for the spec v1/v2 design, whose instrument matched posts to debunked claims with retrieval
plus NLI. The adopted direction needs text *classification*, not claim matching. Kept in case a
later design returns to claim-level circulation.

#### Benchmarks and shared tasks

- **FEVER** — Thorne, J., et al. "FEVER: a large-scale dataset for Fact Extraction and VERification." *NAACL*, 2018. **[K]** · also FEVEROUS (adds tables/structured evidence). **[K]** Non-optional only if a FEVER-trained NLI checkpoint comes back into the stack.
- **AVeriTeC** — "AVeriTeC: A Dataset for Real-world Claim Verification with Evidence from the Web." arXiv:2305.13117 **[V-partial]** — <https://arxiv.org/pdf/2305.13117> · <https://openreview.net/forum?id=fKzSz0oyaI>. 4,568 real-world claims from 50 fact-checking organizations.
- **CLEF CheckThat!** — annual shared-task series since 2018, multilingual. **[V-partial]** Includes check-worthiness ranking and verified-claim retrieval.
- "Ev2R: Evaluating Evidence Retrieval in Automated Fact-Checking." arXiv:2411.05375 **[V-partial]**
- "QuanTemp: A real-world open-domain benchmark for fact-checking numerical claims." arXiv:2403.17169 **[V-partial]**
- Claim detection survey (monolingual/multilingual/cross-lingual). arXiv:2401.11969 **[V-partial]** — <https://arxiv.org/html/2401.11969v2>

#### Claim matching

- Kazemi, A., et al. "Claim Matching Beyond English to Scale Global Fact-Checking." *ACL*, 2021. **[K]**
- "Missing Counter-Evidence Renders NLP Fact-Checking Unrealistic for Misinformation." arXiv:2210.13865 **[V]** — <https://arxiv.org/pdf/2210.13865>

#### Claim-linked social-media datasets

- **MuMiN** — 21,565,018 tweets and 1,986,354 users across 26,048 threads, linked to 12,914 fact-checked claims from 115 fact-checking organizations, with graph structure. **[V-partial]**
- **Fakeddit** — ~1,063,106 weakly labeled instances from subreddits, multimodal. **[V-partial]**
- **FakeNewsNet**, **NELA-GT** (news articles, arXiv:1904.01546), **CREDBANK**, **Twitter15/16** **[V-partial]**
- MediaFutures fake-news dataset catalogue **[V-partial]** — <https://mediafutureseu.github.io/fakenewsdatasets.html>

#### LLM-era fact-checking methods

- "Are Large Language Models Good Fact Checkers: A Preliminary Study." arXiv:2311.17355 **[V-partial]**
- "Evidence-backed Fact Checking using RAG and Few-Shot In-Context Learning with LLMs." arXiv:2408.12060 **[V-partial]**
- "ClaimCheck: Real-Time Fact-Checking with Small Language Models." arXiv:2510.01226 **[V-partial]** — relevant to the long-term consumer-tool goal, where latency and model size bind.
- "DEFAME: Dynamic Evidence-based FAct-checking with Multimodal Experts." arXiv:2412.10510 **[V-partial]**

#### Claim-level and cross-platform circulation

- "Lost in translation: using global fact-checks to measure multilingual misinformation prevalence, spread, and evolution." arXiv:2310.18089 **[V]** — <https://arxiv.org/pdf/2310.18089>. Claim-level, not post-level. 11.7% of claims fact-checked more than once; 88.2% of fact-checks address a claim never previously checked.
- "Analyzing Misinformation Claims During the 2022 Brazilian General Election on WhatsApp, Twitter, and Kwai." *IJPOR* 36(3), 2024. **[V]** — <https://academic.oup.com/ijpor/article/36/3/edae032/7709027>. Little content overlap across platforms.
- "Cross-Platform Narrative Prediction: Leveraging Platform-Invariant Discourse Networks." The Web Conference 2026. arXiv:2510.09464 **[V]**

#### Ideology and community inference

Only if inferred communities re-enter scope.

- Barberá, P. "Birds of the Same Feather Tweet Together: Bayesian Ideal Point Estimation Using Twitter Data." *Political Analysis* 23(1), 2015. **[K/V]** — <https://www.researchgate.net/publication/256026064_Birds_of_the_Same_Feather_Tweet_Together_Bayesian_Ideal_Point_Estimation_Using_Twitter_Data>
- Conover, M., et al. "Political Polarization on Twitter." *ICWSM*, 2011. **[K]** — retweet networks segregate by ideology, mention networks do not.
- "Retweet-BERT: Political Leaning Detection Using Language Features and Information Diffusion." *ICWSM*. **[V]** — <https://ojs.aaai.org/index.php/ICWSM/article/download/22160/21939/26223>
- "Community Detection in Political Twitter Networks using Nonnegative Matrix Factorization." arXiv:1608.01771 **[V]**

#### Data sources

- Google Fact Check Tools API docs **[V]** — <https://developers.google.com/fact-check/tools/api>

---

## Reading method

Per the `james-research-papers` workflow, build a **quote bank** as you go: verbatim passages
with page numbers, each labeled by topic. For empirical papers, capture the four things at the
end of this section as well.

### Reading as an ML person (added 2026-08-06)

The contribution is an **instrument** (decisions log, 2026-09-27), so the findings are not the
part to mine — the *methods and appendices* are. Six things to look for, roughly in order of how
often they pay off:

1. **Every hand-labeled step is an automation target.** When a paper says "two annotators
   labeled 500 posts, κ = 0.71," that is a task nobody automated — and the paper hands you the
   rubric, the label definitions, and the agreement statistics. That is a ready-made evaluation
   set and a ground-truth definition, which is usually the hardest thing to obtain. *(This is
   exactly how the adopted direction was found in Parekh et al.)*
2. **Every sample restriction is a scaling failure in disguise.** "We restricted to English."
   "We sampled 1,000 posts." "We limited to two fact-check sites." Restrictions exist because
   something did not scale. Ask what capability would have removed each one.
3. **What did they have to build?** Ask of every study: what tooling existed before this paper
   and what did the authors write themselves? Often buried in a data appendix. Released code is
   a baseline you can run; unreleased code is a reproducibility gap, which is itself a
   contribution.
4. **Where is the modeling, and how much of it is there?** James's own note on Slaughter et al.
   — that the features were raw empirical values with little post-processing, and the real
   modeling sat in predicting the counterfactual trajectory — is exactly this read. A paper
   thin on modeling has room for an instrument; a paper dense with it may already be occupied.
5. **Did they report error rates for their ML components?** Computational social science
   frequently runs a classifier, does not report precision, recall, or agreement, and then treats
   the output as ground truth downstream. When you find that, you have found both a
   methodological weakness and an argument for this project's validation gate (hard rule 1,
   being rewritten for classification — 2026-09-28 PENDING).
6. **Map each computational step onto a task taxonomy** — the generic classification /
   retrieval / clustering / counterfactual-estimation set, or the fact-checking pipeline in the
   TACL survey (§7). Over ten papers this builds a map of which steps are solved, which are
   hand-done, and which nobody attempts.

Practical consequence: for these papers, read **methods, data availability, appendices, and
limitations** closely, and skim results. That is the reverse of how you would read the same paper
for a political science argument.

### For labeling papers specifically (added 2026-10-13)

Most of §1, §2, and §4 are papers that label text. For those, record:

1. **The label set and its definitions** — and whether a category is a residual bin, like
   Parekh's Unspecified.
2. **Who labeled, how many, and how much was double-coded.**
3. **The agreement statistic and which one** (κ, α, F1 between annotators). They are not
   interchangeable.
4. **Whether the labels and code were released.**

---

The original four, still required for every empirical paper:

1. **Unit of analysis** — what was one row in their data?
2. **Outcome** — what number moved, measured how, over what window?
3. **Identification** — what made them believe the effect was causal rather than correlational?
   *(For instrument papers, read this as: what made them believe the labels were right?)*
4. **Stated limitation** — what did the authors say they could not do?

Item 4 is where research questions come from. Authors are reliable about naming their own gaps,
and a gap named in a published paper is a gap the field agrees exists.
