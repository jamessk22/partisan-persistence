# Reading list — Partisan Persistence

Assembled 2026-07-28, during the project reassessment. **Revised 2026-08-06**, after James read
Slaughter et al. and most of Parekh et al., moved away from the Community Notes angle, and
clarified that the intended contribution is CS / data science / ML rather than political science.
Sections added on that date are marked. **Revised 2026-09-25**: added Tier 1B, the sources behind
`direction.md`, and corrected two citations. Ordered by **when to read it**, not by topic.

## How to use this

Tier 1 is what you read *before* drafting candidate research questions — these seven will change
what you write. Tier 2 is for narrowing a question once you have candidates. Tier 3 is method
and instrument reading you don't need until a design is fixed.

Do not read Tier 2 or 3 first. Orientation is supposed to be brief and broad; depth comes after
the question exists.

### Citation confidence

- **[V]** — **every field** (authors, title, venue, year, link) surfaced and verified in search.
- **[V-partial]** — link and title verified; **author or venue supplied from memory and not
  checked.** Treat as unverified until you confirm it.
- **[K]** — entirely from Claude's background knowledge. **Confirm before it goes in a
  bibliography.** Author/year/venue may be off.

> **Why this got stricter, 2026-07-28.** The original version of this file attributed the PNAS
> paper below to "Chuai et al." and marked it **[V]**. The link and title were verified; the
> author name was supplied from memory and was wrong — the paper is Slaughter et al., and Chuai
> is a different researcher whose separate Community Notes work that paper cites. James caught
> it. The tag was applied to the whole entry when only part of it had been checked, so **[V]**
> now means every field was verified, not just the one that was easy to check.

### Access

No institutional affiliation, so open-access status matters. arXiv, PMC, PNAS open articles,
and HKS Misinformation Review are free. Paywalled items are flagged; check school library
access or email the author — authors send PDFs on request and almost always say yes.

---

## Tier 1 — read before drafting questions

Seven papers. These define what is already known, which is the only way to judge whether a
candidate question is worth a year.

### 1. Slaughter, I., Peytavin, A., Ugander, J., & Saveski, M. "Community notes reduce engagement with and diffusion of false information online." *PNAS*, 18 Sept 2025. **[V]**
DOI 10.1073/pnas.2503413122 · <https://www.pnas.org/doi/10.1073/pnas.2503413122> · open via
[PMC12478135](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12478135/) · preprint
<https://arxiv.org/abs/2502.13322> (earlier title: "Community Notes *Moderate* Engagement…")
Information School, Univ. of Washington; Management Science & Engineering, Stanford; Statistics
& Data Science, Yale.

**The single most important paper for you.** It is the result your previous X design was built
to produce. Read it first and read it closely.

Extract: the exact outcome variables and how they were operationalized; the size of the
attached-note effect (46.1% reposts, 44.1% likes, 21.9% replies, 13.5% views) vs. the much
smaller overall effect once pre-note activity is accounted for; the finding that the effect is
weaker for users close to the poster and stronger for distant users; the timing figure. Then
ask the question that matters — **what could their data not tell them?**

**Read alongside it:** "Understanding the strengths and limitations of community-based responses
to misinformation," *PNAS*, DOI 10.1073/pnas.2524004122 **[V-partial]** —
<https://www.pnas.org/doi/10.1073/pnas.2524004122>. Appears to be a companion commentary. A
commentary on the paper you care most about is the cheapest possible way to find out what
experts think its limitations are, which is where your question comes from.

### 2. Parekh, D., Margolin, D., & Ruths, D. "Comparing Audience Appreciation to Fact-Checking Across Political Communities on Reddit." *Proceedings of the 12th ACM Conference on Web Science (WebSci '20)*, 2020. **[V]** *(full author list read from the paper, 2026-08-17 — see `direction.md`)*
<https://dl.acm.org/doi/10.1145/3394231.3397904> · likely paywalled, check for author preprint

The closest published work to your **original** idea. Compares how fact-checking is received
across political subreddits. **Now the base paper for the adopted direction** — `direction.md`
has the key numbers, read from the paper.

Extract: what exactly they measured (comment score as appreciation), which subreddits, what
period. Pay attention to the gap between *reception of a fact-check* and *continued circulation
of the claim* — that gap is where your interest lives, and this paper does not close it.

### 3. "Engagement with fact-checked posts on Reddit." *PNAS Nexus* 2(3): pgad018, 2023. **[V]**
<https://academic.oup.com/pnasnexus/article/2/3/pgad018/7008465> · open

The other closest paper. Reddit, fact-checks, engagement. **Still unread, and load-bearing** for
any scale claim in `direction.md`: it collected all Reddit fact-check links 2016–2018.

Extract: their unit of analysis, their fact-check source, and how they linked a fact-check to
Reddit content. That linkage problem is your pipeline's whole job — see how someone else solved
it and at what cost.

### 4. Cagé, J., Gallo, N., Hengel, M., Henry, E., & Huang, Y. "Fact-Checking and Misinformation: Evidence from the Market Leader." CEPR DP20895 / SSRN, 2025–26. **[V]**
<https://cepr.org/publications/dp20895> · <https://papers.ssrn.com/sol3/Delivery.cfm/5868423.pdf?abstractid=5868423&mirid=1> · open

Professional (not crowdsourced) fact-checking at scale on Facebook, via an 18-month AFP
partnership. ~8% circulation reduction, driven entirely by "False"-rated stories; users twice
as likely to delete fact-checked posts.

Extract: the contrast with Community Notes. Different platform, different checker, similar
direction, very different magnitude. **Why?** If you can articulate why 8% and 46% are both
right, you understand the moderator structure of this literature.

### 5. Nyhan, B. "Why the backfire effect does not explain the durability of political misperceptions." *PNAS* 118(15): e1912440117, 2021. **[V-partial]** *(corrected 2026-09-25 from "117(27)"; volume 118 confirmed via the ADS record, issue number not separately checked)*
<https://www.pnas.org/doi/10.1073/pnas.1912440117> · open

This is the paper that corrects the intuition you started with. Corrections generally *do* move
beliefs toward facts; backfire is rare. Misperceptions persist for other reasons.

Extract: the alternative explanations for durability. Your Jubilee observation was real, but
the mechanism you assumed for it is probably wrong, and the actual mechanisms are more
interesting.

### 6. Ecker, U. K. H., et al. "Corrections of political misinformation: no evidence for an effect of partisan worldview in a US convenience sample." *Philosophical Transactions of the Royal Society B* 376(1822), 2021. **[V]**
<https://royalsocietypublishing.org/rstb/article/376/1822/20200145/31526/Corrections-of-political-misinformation-no> · open via PMC

Read immediately after #5, as the counterweight. The literature contains findings that
retractions were **ineffective for conservative participants when the misinformation was
worldview-congruent**, with the asymmetry running along partisan lines — and findings like this
one that fail to detect a worldview effect.

Extract: **the disagreement itself.** This is a genuinely contested area, and contested areas
are where a new study has room. Note carefully that both are *experiments* — the belief-side
literature is lab work, and observational platform data measures behavior instead. That split
is the trap you fell into once already.

### 7. Guo, Z., Schlichtkrull, M., & Vlachos, A. "A Survey on Automated Fact-Checking." *Transactions of the ACL (TACL)*, 2022. **[V-partial]**
<https://direct.mit.edu/tacl/article/doi/10.1162/tacl_a_00454/109469/A-Survey-on-Automated-Fact-Checking> ·
arXiv:2108.11896 · open · companion bibliography:
<https://github.com/Cartus/Automated-Fact-Checking-Resources>

**Added 2026-08-06 and promoted to Tier 1 because James's contribution is meant to be
CS/ML, not political science.** This is the map of *his* field. Everything else in Tier 1 is
about findings; this is about instruments.

The field decomposes automated fact-checking into: **(i) claim detection** — which sentences
are worth checking; **(ii) evidence retrieval** — find sources that support or refute;
**(iii) claim verification** — verdict prediction plus justification production.

Read it to place your pipeline inside that decomposition. Two consequences you need to face
early: your "claim matching" step is a **named task with existing benchmarks and baselines**,
which means you cannot claim novelty for the task itself — but it also means you have
standardized evaluation, published baselines to compare against, and a venue that understands
what you built. That is a far better position than inventing a task nobody can score.

---

## Tier 1B — sources behind the direction (added 2026-09-25; direction adopted 2026-09-27)

Collected in the 2026-08-11 starred-opportunities review and the two 2026-08-17 prior-work scans,
but never added here. `direction.md` has what each one means for the project. Tags reflect how
they were found: titles and links surfaced in search, authors mostly unchecked.

**Unread and load-bearing — read before R1:**

- "Why They Link: An Intent Taxonomy for Including Hyperlinks in Social Posts." arXiv:2601.17601,
  Jan 2026. **[V-partial]** — <https://arxiv.org/html/2601.17601>. Nearest work to part (a).
- PNAS Nexus pgad018 — Tier 1 #3 above.

**Closest ML neighbours:**

- Lee, Tian, Brillantes, Mihăiță & Rizoiu. "Long Live Fine-Tuning: Task-Specific Transformers
  Outperform Zero-Shot LLMs for Misinformation Response Classification on Reddit."
  arXiv:2606.04274, 2026. **[V-partial]** — <https://arxiv.org/abs/2606.04274>. Read 2026-08-17;
  different construct, usable baseline.
- "Corrective or Backfire: Characterizing and Predicting User Response to Social Correction."
  *ACM WebSci 2024*. DOI 10.1145/3614419.3644004 · arXiv:2403.04852 **[V-partial]**
- "Characterizing and Predicting Social Correction on Twitter." arXiv:2303.08889 **[V-partial]**

**Counterspeech — the named neighbourhood:**

- "NLP for Counterspeech against Hate: A Survey and How-To Guide." arXiv:2403.20103 **[V-partial]**
- "A Taxonomy of Response Strategies to Toxic Online Content." arXiv:2509.09921 **[V-partial]**

**Inductive coding — for part (b):**

- "Concept Induction: Analyzing Unstructured Text with High-Level Concepts Using LLooM."
  arXiv:2404.12259 **[V-partial]**
- "Exploring Inductive and Deductive Qualitative Coding With AI" (Penn State). **[K]** — find the
  citation before using it.
- "Data Plus Theory Equals Codebook: Leveraging LLMs for Human-AI Codebook Development." *JEDM*.
  **[K]** — find the citation before using it.

**Scale context:**

- "Political Bias and Factualness in News Sharing Across more than 100,000 Online Communities."
  **[K]** — 550M Reddit links 2015–2019; closes Candidate 1.

---

## Tier 2 — read while narrowing a question

### Community Notes / crowdsourced checking

**Read the volume of this section as a finding in itself.** There is a lot of active work here,
much of it from 2025–2026. That is what a crowded space looks like, and it is the strongest
argument against any question whose whole contribution sits inside it.

**Chuai, Y., and colleagues** — a distinct and substantial body of work from the PNAS paper
above, which cites it. Worth reading as a group:

- Chuai, Y., et al. "Did the Roll-Out of Community Notes Reduce Engagement With Misinformation on X/Twitter?" arXiv:2307.07960 **[V-partial]** — <https://arxiv.org/abs/2307.07960> · also <https://orbilu.uni.lu/bitstream/10993/59462/1/3686967.pdf>. **Read this directly against Slaughter et al.** It asks about the *platform-level rollout*, not individual noted posts — a different unit of analysis on a similar question. I have not read the result, so check whether the two agree. If they don't, that tension is a live opening.
- Chuai, Y., et al. "Community-based fact-checking reduces the spread of misleading posts on social media." arXiv:2409.08781 **[V-partial]** — <https://arxiv.org/abs/2409.08781>
- Chuai, Y., et al. "Consensus Stability of Community Notes on X." *Proc. ACM Web Conference 2026*. arXiv:2601.14002 **[V-partial]** — <https://doi.org/10.1145/3774904.3792987>

**Others:**

- "Can Community Notes Replace Professional Fact-Checkers?" arXiv:2502.14132 **[V-partial]** — <https://arxiv.org/pdf/2502.14132>
- "Community Fact-Checks Trigger Moral Outrage in Replies to Misleading Posts on Social Media." arXiv:2409.08829 **[V-partial]** — <https://arxiv.org/pdf/2409.08829>. Relevant because *replies* are a belief-adjacent signal that is cheaper to observe than belief.
- "Community notes increase trust in fact-checking on social media." **[V-partial]** — <https://pmc.ncbi.nlm.nih.gov/articles/PMC11212665/>. **Note the outcome variable: trust, not engagement.** One of the few in this space measuring something on the belief side of the split.
- "Community Notes are Vulnerable to Rater Bias and Manipulation." arXiv:2511.02615 **[V-partial]** — <https://arxiv.org/html/2511.02615>. Directly relevant to your "transparently biased, not unbiased" framing. If your correction source is itself manipulable, that belongs in your limitations section whether or not a reviewer raises it.
- "Timeliness, Consensus, and Composition of the Crowd: Community Notes on X." arXiv:2510.12559 **[V-partial]** — <https://arxiv.org/pdf/2510.12559>. Compare its timing findings against your own audit's measured 0.3-day publication lag.
- "Request a Note: How the Request Function Shapes X's Community Notes System." *Proc. 2026 CHI Conference on Human Factors in Computing Systems.* arXiv:2509.09956 **[V-partial]** — <https://dl.acm.org/doi/10.1145/3772318.3790524> · preprint <https://arxiv.org/pdf/2509.09956> · <https://research.chalmers.se/publication/548591/file/548591_Fulltext.pdf>

  On `NoteRequests` — the table your audit flagged as a possible control pool. Read it for what
  the schema cannot tell you: **who** files requests and why, whether requesting is strategic or
  partisan, and how the request function changes what writers write about. If requesting is a
  political act rather than a neutral flag, any control pool built from it inherits that bias
  invisibly.

  Verified mechanics (X Help / Community Notes guide, 2026-07-28): anyone with a verified phone
  number can request, initially **5 requests/day**, with limits rising or falling based on whether
  past requests were judged useful; a post must reach **≥5 requests** to be surfaced to top
  writers. That last figure is a threshold in the mechanism. **Unverified:** whether the public
  table permits reconstructing per-post request counts, and whether the threshold has been stable
  over time. Check both yourself before treating the threshold as usable.
- Bulovic, V., & Yasseri, T. Four-year Community Notes resource paper, 2021-01 to 2025-01. **[K]** — already cited in `docs/community-notes-audit/community-notes-audit.md` §9; get the real citation from there.

### Reddit as a venue

- "Sub-Standards and Mal-Practices: Misinformation's Role in Insular, Polarized, and Toxic Interactions on Reddit." arXiv:2301.11486 **[V]** — <https://arxiv.org/pdf/2301.11486>. Right-leaning subreddits, unreliable-source comments, 32% toxicity difference.
- "Crowdsourcing the Mitigation of disinformation and misinformation: spontaneous community-based moderation on Reddit." *Online Social Networks and Media*, 2024. **[V]** — <https://www.sciencedirect.com/science/article/pii/S2468696424000168>
- "News Source Credibility Assessment: A Reddit Case Study" (CREDiBERT). arXiv:2402.10938 **[V]** — <https://arxiv.org/html/2402.10938v1>
- Baumgartner, J., et al. "The Pushshift Reddit Dataset." *ICWSM*, 2020. **[K]** — the canonical citation if you use Reddit archives. Read it for what the dataset does and does not contain.

### Spread, polarization, community structure

- Vosoughi, S., Roy, D., & Aral, S. "The spread of true and false news online." *Science* 359(6380), 2018. **[K]** — the paper everyone cites. Know it well enough to say what it did *not* show.
- Cinelli, M., et al. "The echo chamber effect on social media." *PNAS* 118(9), 2021. **[K]**
- "Quantifying echo chamber effects in information spreading over political communication networks." *EPJ Data Science*, 2019. **[V]** — <https://link.springer.com/article/10.1140/epjds/s13688-019-0213-9>
- "Partisan asymmetries in exposure to misinformation." **[V]** — <https://pmc.ncbi.nlm.nih.gov/articles/PMC9484720/>
- Nikolov, D., et al. "Right and left, partisanship predicts (asymmetric) vulnerability to misinformation." *HKS Misinformation Review*. arXiv:2010.01462 **[V]** — open
- "Misinformation and Its Correction," Ch. 8 in *Social Media and Democracy* (Cambridge). **[V]** — <https://www.cambridge.org/core/books/social-media-and-democracy/misinformation-and-its-correction/61FA7FD743784A723BA234533012E810>. Good consolidated overview; use it to find citations, not as a citation.

### Claim-level and cross-platform circulation

- "Lost in translation: using global fact-checks to measure multilingual misinformation prevalence, spread, and evolution." arXiv:2310.18089 **[V]** — <https://arxiv.org/pdf/2310.18089>. **Claim-level, not post-level.** 11.7% of claims fact-checked more than once. Closest existing work to the recurring-claim construct your pipeline assumes.
- "Analyzing Misinformation Claims During the 2022 Brazilian General Election on WhatsApp, Twitter, and Kwai." *IJPOR* 36(3), 2024. **[V]** — <https://academic.oup.com/ijpor/article/36/3/edae032/7709027>. Found **little content overlap across platforms** — read before committing to any cross-venue claim-linked design.
- "Cross-Platform Narrative Prediction: Leveraging Platform-Invariant Discourse Networks." The Web Conference 2026. arXiv:2510.09464 **[V]**

---

## Tier 2B — the broader field (added 2026-08-06)

Added when James moved away from the Community Notes angle. Everything above is about *one*
correction mechanism on *one or two* platforms. This section is the rest of the field.

### Coverage — how much misinformation is corrected at all

**This is the least-answered question in the whole field, and it is where Slaughter et al.'s
limitation #4 lives.** Measuring coverage requires identifying misleading posts at scale, which
is why almost nobody has done it.

- Pennycook, G., Bear, A., Collins, E., & Rand, D. G. "The Implied Truth Effect: Attaching Warnings to a Subset of Fake News Headlines Increases Perceived Accuracy of Headlines Without Warnings." *Management Science*, 2020. **[V]** — [PDF](https://static1.squarespace.com/static/51ed234ae4b0867e2385d879/t/5e5ebaa3f840e43f8fe6ea5d/1583266468630/2020+Pennycook+et+al+-+Management+Science.pdf) · [SSRN](https://papers.ssrn.com/sol3/Delivery.cfm/SSRN_ID3433850_code2434952.pdf?abstractid=3035384&mirid=1)

  **Read this next.** Labeling *some* false content makes *unlabeled* false content look more
  accurate. It is Slaughter's limitation #5, and its magnitude depends entirely on coverage —
  which is limitation #4. The two are one problem. Note the fix they found: verifying some true
  headlines eliminates and slightly reverses the effect.

- Allen, J., Arechar, A. A., Pennycook, G., & Rand, D. G. "Scaling up fact-checking using the wisdom of crowds." *Science Advances*, 2021. **[V-partial]** — <https://www.science.org/doi/10.1126/sciadv.abf4393>. The intellectual ancestor of Community Notes; read it for how they framed the scale problem.
- "Measuring receptivity to misinformation at scale on a social media platform." *PNAS Nexus* 3(10), 2024. **[V-partial]** — <https://academic.oup.com/pnasnexus/article/3/10/pgae396/7754768>
- "Lost in translation" (listed above) reports **88.2% of fact-checks address a claim never previously checked** — claim-level coverage evidence you already have in hand.

### Other correction mechanisms — beyond crowdsourced notes

- "The global effectiveness of fact-checking: Evidence from simultaneous experiments in Argentina, Nigeria, South Africa, and the United Kingdom." *PNAS*, 2021. **[V-partial]** — <https://www.pnas.org/doi/10.1073/pnas.2104235118> · open
- "When are Fact-Checks Effective? An Experimental Study on the Inclusion of the Misinformation Source and the Source of Fact-Checks in 16 European Countries." *Mass Communication and Society*, 2024. **[V-partial]** — <https://www.tandfonline.com/doi/full/10.1080/15205436.2024.2321542>
- "You've been fact-checked! Examining the effectiveness of social media fact-checking against the spread of misinformation." **[V-partial]** — <https://www.sciencedirect.com/science/article/pii/S2772503023000506>
- "Misinformation Warning Labels: Twitter's Soft Moderation Effects on COVID-19 Vaccine Belief Echoes." arXiv:2104.00779 **[V-partial]**
- "Look who's watching: platform labels and user engagement on state-backed media outlets." arXiv:2107.06978 **[V-partial]**
- "Countering Misinformation: Evidence, Knowledge Gaps, and Implications of Current Interventions." *European Psychologist* 28(3), 2023. **[V-partial]** — <https://econtent.hogrefe.com/doi/10.1027/1016-9040/a000492>. **Read the knowledge-gaps section specifically.** A published inventory of what the field admits it does not know.

### Prebunking / inoculation — the other half of the intervention space

Corrections act *after*; inoculation acts *before*. Worth knowing the boundary of your topic
even if you never study it.

- "The Impact of Prebunking Interventions Against Misinformation on Discrimination Ability and Criterion: An IPD Network Meta-Analysis" (N = 30,530, 30 experiments). **[V-partial]** — <https://www.researchsquare.com/article/rs-6660774/v1>
- "A signal detection theory meta-analysis of psychological inoculation against misinformation" (33 experiments, N = 37,075). **[V-partial]** — <https://www.sciencedirect.com/science/article/pii/S2352250X25002076>
- "Prebunking misinformation techniques in social media feeds: Results from an Instagram field study" (375,597 users). *HKS Misinformation Review*. **[V-partial]** — open

### Venues beyond Reddit and X — including bounded ideological platforms

**Note the pattern: the platforms with the sharpest ideological boundaries have open research
datasets, because they are small enough that researchers built and released them.**

- "iDRAMA-Scored-2024: A Dataset of the Scored Social Media Platform from 2020 to 2023." arXiv:2405.10233 **[V-partial]**
- "A Large Open Dataset from the Parler Social Network." **[V-partial]** — see also "Temporal Analysis of Misinformation on Parler," arXiv:2306.13913, on a platform that *deliberately has no fact-checking* — a natural contrast case.
- "Truth Social Dataset." arXiv:2303.11240 **[V-partial]** — reportedly ~1 in 150 posts is an election-related rumor; communities described as ideologically insular.
- "Quantifying Political Partisanship for Cross-Platform Analyses." arXiv:2607.21842 **[V-partial]**
- Pew Research Center, "Key facts about the social media platform Gab," 2023. **[V-partial]**
- "Expert-led Debunking of Health Misinformation on TikTok." *Proc. CHI 2026.* **[V-partial]** — <https://dl.acm.org/doi/10.1145/3772318.3790857>
- "How effective are TikTok misinformation debunking videos?" *HKS Misinformation Review*. **[V-partial]** — open

### Platform access context — read before choosing a venue

- TikTok granted researcher API access in March 2025; **Meta and YouTube did not respond** to comparable requests. **[V-partial]**
- Science Feedback consortium, first large-scale cross-platform disinformation prevalence measurement across six platforms, released Dec 2025 (data window Mar–Apr 2025). **[V-partial]**
- **Since early 2025, platforms have broadly retreated from fact-checking commitments**, cutting programs and staff. **[V-partial]** This is context your framing needs: you are studying an intervention that is being withdrawn, which sharpens the "so what" considerably.

### Reddit archive precedent — for the legal/ethical judgment

- Baumgartner, J., et al. "The Pushshift Reddit Dataset." *ICWSM*, 2020. **[V-partial]** — <https://ojs.aaai.org/index.php/ICWSM/article/download/7347/7201/10577>. **100+ papers across disciplines** used it in its first four years.
- Still in active use in 2025–26 papers, e.g. "Quantifying correlations between information overload and fake news during COVID-19: a Reddit study with BERT" (arXiv:2601.00496), "Exploring Climate Change Discourse: Measurements and Analysis of Reddit Data" (arXiv:2412.01111), "Unveiling Scaling Laws in the Regulatory Functions of Reddit" (arXiv:2407.12063), "Classifying Conspiratorial Narratives At Scale" (arXiv:2404.00141). **[V-partial]**

  **Precedent is not permission.** These establish a disciplinary norm, not a legal safe harbor,
  and most predate Reddit's July 2026 takedown request to Academic Torrents. Treat this as
  evidence for a judgment you make and log, not as the judgment itself.

---

## Tier 2C — the ML side of the field (added 2026-08-06)

Added when James clarified that the intended contribution is computer science / data science /
machine learning, with political science as the grounding rather than the discipline.

**Why this section changes the calculus.** Everything in Tier 1 and 2 asks "is this finding
new?" A methods contribution is judged differently: an instrument can be valuable even when
applied to a well-studied question, because the contribution is the capability, not the result.
Slaughter et al. could not measure coverage because doing so needs "a scalable method for
identifying misleading posts" — **a missing instrument, stated by the authors.** That is a
methods gap, and methods gaps do not close just because the surrounding findings are crowded.

### Benchmarks and shared tasks — the evaluation infrastructure

- **FEVER** — Thorne, J., et al. "FEVER: a large-scale dataset for Fact Extraction and VERification." *NAACL*, 2018. **[K]** · also FEVEROUS (adds tables/structured evidence). **[K]**
- **AVeriTeC** — "AVeriTeC: A Dataset for Real-world Claim Verification with Evidence from the Web." arXiv:2305.13117 **[V-partial]** — <https://arxiv.org/pdf/2305.13117> · <https://openreview.net/forum?id=fKzSz0oyaI>. **4,568 real-world claims from 50 fact-checking organizations**, annotated with question-answer decomposition and justifications. Built specifically to fix the flaws in earlier sets — artificial claims, no evidence annotations, evidence published *after* the claim. If you build a verification component, this is what you evaluate on.
- **CLEF CheckThat!** — annual shared-task series since 2018, multilingual. **[V-partial]** Includes check-worthiness ranking and **verified-claim retrieval**, which is your claim-matching step under the field's own name. Shared tasks publish leaderboards, so you get free baselines.
- "Ev2R: Evaluating Evidence Retrieval in Automated Fact-Checking." arXiv:2411.05375 **[V-partial]** — read before designing your own evaluation metric.
- "QuanTemp: A real-world open-domain benchmark for fact-checking numerical claims." arXiv:2403.17169 **[V-partial]**
- Claim detection survey (monolingual/multilingual/cross-lingual). arXiv:2401.11969 **[V-partial]** — <https://arxiv.org/html/2401.11969v2>

### Claim-linked social-media datasets — read before building a corpus

**Someone may have already built the thing you were going to spend three months building.**

- **MuMiN** — a misinformation benchmark of **21,565,018 tweets and 1,986,354 users across 26,048 threads, linked to 12,914 fact-checked claims from 115 fact-checking organizations**, with graph structure. **[V-partial]** This is claim-to-post linkage, pre-built, at scale. Find out exactly what it contains, whether the tweet content is rehydratable post-2023, and what it does *not* have — but do that **before** designing any collection.
- **Fakeddit** — ~1,063,106 weakly labeled instances from subreddits, multimodal. **[V-partial]**
- **FakeNewsNet**, **NELA-GT** (news articles, arXiv:1904.01546), **CREDBANK**, **Twitter15/16** **[V-partial]**
- MediaFutures fake-news dataset catalogue **[V-partial]** — <https://mediafutureseu.github.io/fakenewsdatasets.html>. A curated index; start here rather than searching one dataset at a time.

### LLM-era methods

- "Are Large Language Models Good Fact Checkers: A Preliminary Study." arXiv:2311.17355 **[V-partial]**
- "Evidence-backed Fact Checking using RAG and Few-Shot In-Context Learning with LLMs." arXiv:2408.12060 **[V-partial]**
- "ClaimCheck: Real-Time Fact-Checking with Small Language Models." arXiv:2510.01226 **[V-partial]** — relevant to any consumer-tool ambition, where latency and model size are the binding constraints.
- "DEFAME: Dynamic Evidence-based FAct-checking with Multimodal Experts." arXiv:2412.10510 **[V-partial]**

---

## Tier 3 — method and instrument, once a design is fixed

### Claim matching / automated fact-checking

- Thorne, J., et al. "FEVER: a large-scale dataset for Fact Extraction and VERification." *NAACL*, 2018. **[K]** — **non-optional if you use a FEVER-trained NLI checkpoint.** You cannot defend a model whose training task you have not read.
- Kazemi, A., et al. "Claim Matching Beyond English to Scale Global Fact-Checking." *ACL*, 2021. **[K]** — claim matching as a named task with an established evaluation setup.
- "Missing Counter-Evidence Renders NLP Fact-Checking Unrealistic for Misinformation." arXiv:2210.13865 **[V]** — <https://arxiv.org/pdf/2210.13865>. **Read this even if it stings.** A skeptical paper about whether the thing your pipeline does is tractable at all. Seek out the strongest argument against your instrument before you build it.

### Ideology and community inference (only if inferred communities re-enter scope)

- Barberá, P. "Birds of the Same Feather Tweet Together: Bayesian Ideal Point Estimation Using Twitter Data." *Political Analysis* 23(1), 2015. **[K/V]** — <https://www.researchgate.net/publication/256026064_Birds_of_the_Same_Feather_Tweet_Together_Bayesian_Ideal_Point_Estimation_Using_Twitter_Data>
- Conover, M., et al. "Political Polarization on Twitter." *ICWSM*, 2011. **[K]** — retweet networks segregate by ideology, mention networks do not.
- "Retweet-BERT: Political Leaning Detection Using Language Features and Information Diffusion." *ICWSM*. **[V]** — <https://ojs.aaai.org/index.php/ICWSM/article/download/22160/21939/26223>
- "Community Detection in Political Twitter Networks using Nonnegative Matrix Factorization." arXiv:1608.01771 **[V]**

### Data sources

- Google Fact Check Tools API docs **[V]** — <https://developers.google.com/fact-check/tools/api>
- Arctic Shift API **[V]** — <https://github.com/ArthurHeitmann/arctic_shift/blob/master/api/README.md>
- Academic Torrents Reddit bulk archive **[V]** — <https://academictorrents.com/details/85a5bd50e4c365f8df70240ffd4ecc7dec59912b>

---

## Reading method

Per the `james-research-papers` workflow, build a **quote bank** as you go: verbatim passages
with page numbers, each labeled by topic. But for empirical papers, capture four things per
paper rather than quotes alone:

### Reading as an ML person (added 2026-08-06)

The four items below still apply. But if the contribution is meant to be an **instrument**, the
findings are not the part to mine — the *methods and appendices* are. Six additional things to
look for, roughly in order of how often they pay off:

1. **Every hand-labeled step is an automation target.** When a paper says "two annotators
   labeled 500 posts, κ = 0.71," that is a task nobody automated — and the paper hands you the
   rubric, the label definitions, and the agreement statistics. That is a ready-made evaluation
   set and a ground-truth definition, which is usually the hardest thing to obtain.
2. **Every sample restriction is a scaling failure in disguise.** "We restricted to English."
   "We sampled 1,000 posts." "We limited to posts above 100 reposts." Restrictions exist because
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
   frequently runs a classifier, does not report precision or recall, and then treats the output
   as ground truth downstream. When you find that, you have found both a methodological weakness
   and an argument for why the ≥90% validation gate matters.
6. **Map each computational step onto the field's task taxonomy** — claim detection → evidence
   retrieval → claim verification (per the TACL survey), or the generic classification /
   retrieval / clustering / counterfactual-estimation set. Over ten papers this builds a map of
   which steps are solved, which are hand-done, and which nobody attempts.

Practical consequence: for these papers, read **methods, data availability, appendices, and
limitations** closely, and skim results. That is the reverse of how you would read the same paper
for a political science argument.

---

The original four, still required for every paper:

1. **Unit of analysis** — what was one row in their data?
2. **Outcome** — what number moved, measured how, over what window?
3. **Identification** — what made them believe the effect was causal rather than correlational?
4. **Stated limitation** — what did the authors say they could not do?

Item 4 is where your research question comes from. Authors are reliable about naming their own
gaps, and a gap named in a published paper is a gap the field agrees exists.
