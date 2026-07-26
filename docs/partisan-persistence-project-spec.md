# PARTISAN PERSISTENCE: MEASURING HOW DEBUNKED CLAIMS SURVIVE IN IDEOLOGICALLY OPPOSED ONLINE COMMUNITIES

**Project specification and implementation plan**
James Skowronek — July 2026

---

## 1. Overview

This project studies how misinformation behaves after it has been publicly fact-checked. Rather than asking whether misinformation is widespread (a settled question), it asks a sharper one: when a claim is debunked, does its circulation actually decline, and does that decline differ between left-leaning and right-leaning online communities?

The project has two components:

1. **A claim-matching pipeline** — a fully transparent, auditable ML system that extracts claims from social media posts and matches them against a dated database of professional fact-checks. Every design decision (source lists, weightings, thresholds) is documented and inspectable. This pipeline is the research instrument and a standalone open-source contribution.
2. **A community-comparative analysis** — using the pipeline to build time series of claim circulation before and after each fact-check, compared across ideologically opposed communities.

The field this sits in is computational social science. The methods are data science end to end: API data engineering, embedding models and semantic retrieval, transformer fine-tuning, validated evaluation, time-series analysis, and clustering. The political question is the application domain, not the discipline.

## 2. Research question

**Primary question:** Does exposure to fact-checking affect the circulation of misinformation differently across ideologically opposed online communities?

**Sub-questions:**

1. **Prevalence** — How common are previously debunked claims in each community at baseline?
2. **Decay** — When a claim is fact-checked, does its circulation decline, and does the decay rate differ by community ideology?
3. **Reframing** — Do communities rephrase debunked claims (same claim, new wording) rather than drop them?
4. **Symmetry** — Are these patterns symmetric across the political spectrum, or does one side retain debunked claims longer?

**Hypothesis:** Fact-checks reduce circulation overall, but the effect is significantly weaker within communities whose ideology the claim favors, and reframing partially offsets the measured decay. A null result (fact-checks work equally everywhere) would also be a real finding.

## 3. Goals

**Research goal:** A rigorous, publishable paper answering the question above, completed around February–March 2027.

**Secondary goal:** An open-source, documented claim-matching pipeline with a public validation benchmark. This serves as the pure-CS artifact and the seed of the long-term product.

**Long-term goal (out of scope for the paper):** A usable consumer tool for transparent, auditable claim verification, in the spirit of the Jubilee live fact-check format. The research phase produces the core pipeline and the credibility to build toward this.

## 4. Data sources

All sources are legitimate APIs or public datasets. No ToS-violating scraping.

| Source | Role | Access |
|---|---|---|
| Reddit API | Primary platform. Subreddits provide clean, self-sorted ideological communities. | Official API (rate-limited) |
| X Community Notes | Secondary dataset. Public dump of posts flagged as misleading, with note text and ratings. | Public download |
| ClaimReview fact-checks | Ground truth. Dated verdicts from PolitiFact, Snopes, and FactCheck.org via ClaimReview structured markup. | Scraping of markup / Google Fact Check Tools API |

**Community selection:** A defensible, documented set of left- and right-leaning subreddits (for example r/politics and r/conservative as anchors, plus several others per side). Ideology labels require written justification based on stated community purpose and prior literature, not intuition. This justification is written during Phase 1, before any analysis.

**Fact-check dates are critical.** The entire before/after design depends on knowing when each verdict was published.

## 5. System architecture

The pipeline has five stages. Design decisions at each stage are logged in a decisions document so the full system is auditable.

1. **Ingestion** — Reddit posts and comments from selected subreddits, Community Notes dump, and the ClaimReview corpus, all stored in a single SQLite database. Python throughout: PRAW for the Reddit API, requests for the fact-check and Community Notes sources.
2. **Claim extraction** — Identify check-worthy factual claims within posts. Start rule-based (sentence segmentation plus heuristics), upgrade to a small fine-tuned model if precision demands it.
3. **Embedding and retrieval** — Encode claims and fact-checked claims with a sentence-transformer model. Store vectors and retrieve nearest fact-check candidates for each extracted claim.
4. **Match verification** — An NLI model (DeBERTa fine-tuned on FEVER is the standard choice) confirms whether the post claim and the fact-checked claim are actually the same assertion, filtering out topical-but-different matches.
5. **Aggregation and analysis layer** — Matched claims feed time-series tables keyed by claim, community, and date relative to the fact-check.

**Modeling decision:** Fine-tune existing open models rather than train from scratch. This is standard practice in published fact-verification research, and it puts the effort where the contribution is: the pipeline, the validation, and the analysis.

## 6. Validation

Every downstream finding depends on the matcher being right, so validation is a first-class phase, not an afterthought.

- Hand-label an evaluation set of at least 300 candidate matches (claim–fact-check pairs) as correct match, wrong match, or ambiguous.
- Measure precision and recall of the full pipeline against this set. Target precision above 90% before any analysis runs; false matches poison the time series.
- Iterate on thresholds, models, and extraction rules until the target is met. Publish the evaluation set alongside the pipeline as a benchmark.

## 7. Analysis plan

1. **Time series construction** — For each matched claim, mentions per community per day, aligned to day zero at the fact-check publication date.
2. **Decay comparison** — Pre/post circulation rates by community ideology. Compare decay curves; test whether ideology of the community relative to the claim predicts slower decay.
3. **Reframing detection** — Cluster claim variants in embedding space. A debunked claim that reappears in new wording counts toward persistence, and the reframing rate itself is a measured outcome.
4. **Symmetry analysis** — Repeat the decay analysis in both ideological directions and report both, whatever the result shows.

## 8. Implementation plan

Single language, single database: Python end to end (PRAW, sentence-transformers, Hugging Face transformers, pandas) against one SQLite database file. The Reddit API is a plain HTTPS REST API, so no JavaScript is required despite the docs' example snippets. Each week ends with a stated checkpoint; if a checkpoint slips, the following week absorbs it before anything new starts.

### Phase 1 — Data infrastructure (Weeks 1–2, mid → late July)

**Week 1: Reddit ingestion and schema**

- Register a Reddit API application (script type) and set up OAuth2. Free tier allows 100 requests/minute, which is sufficient if ingestion runs continuously.
- Design and create the SQLite schema (one `research.db` file, version the schema as a `.sql` file in the repo). Core tables:
  - `communities` (id, subreddit name, ideology label, justification reference)
  - `posts` (id, community_id, reddit_id, author hash, title, body, created_utc, score, num_comments)
  - `comments` (id, post_id, reddit_id, body, created_utc, score)
  - `fact_checks` (id, publisher, claim_text, verdict, published_date, url)
  - `claims` (id, source_type, source_id, claim_text, extraction_method)
  - `matches` (id, claim_id, fact_check_id, cosine_similarity, nli_label, nli_confidence, validated)
- Build the Python ingestion script using PRAW (Reddit's official Python wrapper; handles OAuth and rate limiting automatically): pulls new and top posts plus comment trees from target subreddits on a schedule (cron or a simple loop), upserts into SQLite, logs failures. Hash author names at ingestion; usernames are never needed for the analysis.
- Select the subreddit set (3–5 per side, anchored by r/politics and r/conservative) and write the ideology-labeling justification document, citing community self-descriptions and prior literature that has used the same labels.
- Start the decisions log (a markdown file in the repo, dated entries) with the subreddit selections as entry one.
- **Checkpoint:** ingestion running unattended, posts accumulating in SQLite, justification document drafted.

**Week 2: Fact-check corpus and Community Notes**

- Pull the ClaimReview corpus via the Google Fact Check Tools API (free key, structured JSON, includes publisher, claim text, verdict, and date). Supplement with direct ClaimReview markup scraping from PolitiFact, Snopes, and FactCheck.org only where the API's coverage has gaps.
- Normalize verdict vocabularies (each publisher uses different rating labels) into a shared scale: false, mostly false, mixed, mostly true, true. Document the mapping in the decisions log.
- Download the Community Notes public dataset (TSV dumps: notes, ratings, note status history). Load into SQLite (pandas `read_csv` → `to_sql`), filter to notes rated "helpful" on posts flagged as misleading, and store alongside their post text.
- Backfill historical Reddit data for the study window. The Reddit API limits how far back listings reach, so define the study window realistically (roughly the trailing 12 months plus everything collected going forward) and document that constraint.
- **Checkpoint:** fact_checks table populated with dated verdicts, Community Notes loaded, study window defined in writing.

### Phase 2 — Matching pipeline (Weeks 3–4, early August)

**Week 3: Claim extraction, embeddings, and retrieval**

- Claim extraction v1, rule-based: sentence segmentation (spaCy), then filters for declarative sentences containing named entities or numbers, dropping questions, opinions with first-person markers, and very short fragments. Log extraction method per claim so later upgrades are comparable.
- Embed all fact-check claims and extracted post claims with a sentence-transformer (all-mpnet-base-v2 as the default; note the model choice in the decisions log). Runs locally on CPU acceptably at this scale; batch overnight if needed.
- Vector retrieval: FAISS index over fact-check embeddings. For every extracted claim, retrieve top-k (k=5) fact-check candidates above a cosine-similarity floor (start at 0.6, tune during validation).
- **Checkpoint:** every stored claim has candidate fact-check matches with similarity scores in the matches table.

**Week 4: NLI verification and end-to-end run**

- Add the verification stage: a DeBERTa-v3 NLI model fine-tuned on FEVER-class data (an existing Hugging Face checkpoint; fine-tune further only if validation shows it is needed). For each claim–candidate pair, classify entailment/contradiction/neutral in both directions; keep pairs where the models agree the two texts assert the same underlying claim.
- Wire the full pipeline: extraction → embedding → retrieval → NLI filter → matches table, runnable as one batch command over any date range.
- First end-to-end run over everything collected so far. Skim a few hundred matches informally to catch gross failure modes (topic-match-but-different-claim is the expected one) before formal validation.
- **Checkpoint:** one command produces claim–fact-check matches from raw posts, and an informal skim suggests the output is worth validating.

### Phase 3 — Validation (Weeks 5–6, late August)

**Week 5: Evaluation set**

- Sample 300+ candidate matches stratified across similarity scores (not just the confident ones; the boundary cases are where thresholds get set).
- Build a minimal labeling interface (a small Streamlit app or even a terminal loop reading and writing the matches table beats hand-editing rows) and label each pair: correct match, wrong match, or ambiguous. Write a short labeling rubric first so decisions stay consistent, and keep it in the repo.
- Compute precision and recall at the current thresholds.
- **Checkpoint:** labeled evaluation set committed, first precision/recall numbers known.

**Week 6: Iterate to target**

- Tune to precision ≥ 90%: similarity floor, NLI confidence cutoff, extraction filters, and if needed a fine-tuning pass on the NLI model using the labeled pairs (hold out a test split; never tune on the full set).
- Freeze the pipeline configuration once the target is met and record the frozen config in the decisions log. Analysis runs only on the frozen version.
- Rerun the full pipeline end to end on the frozen config.
- **Checkpoint (summer exit criteria):** validated pipeline at ≥ 90% precision, frozen configuration, full match table generated, ingestion still running for the fall.

### Phase 4 — Analysis (September → December, ~3–5 hrs/week)

- **September:** Build the time-series layer: for each matched claim, mentions per community per day, aligned to day zero at the fact-check date. Pure SQL plus pandas; suited to short sessions.
- **October:** Decay analysis. Compare pre/post circulation per claim per community. Model decay with interrupted time-series regression; test whether community ideology relative to the claim's lean predicts the post-fact-check slope. Get comfortable with the statistics here before trusting outputs; this is the learning-heavy stretch.
- **November:** Symmetry analysis (run the decay comparison in both ideological directions) and robustness checks: rerun key results at a stricter match threshold to show findings are not artifacts of matcher noise.
- **December:** Reframing analysis. Cluster claim variants in embedding space (HDBSCAN or agglomerative clustering over the claim vectors); measure how often a debunked claim reappears in new wording, per community.

### Phase 5 — Writing (January → March)

- **January:** Full outline, then methods and limitations sections first while the technical details are fresh. These sections carry the paper's credibility and take the longest.
- **February:** Findings and discussion, figures finalized, full draft complete.
- **March:** Revision passes, repository cleanup (README, decisions log, benchmark release), and the final read-through. Target: paper and repo both done by end of March 2027.

### Standing practices (all phases)

- Every editorial or modeling choice gets a dated entry in the decisions log the day it is made.
- All code in a Git repository from day one; the database schema and pipeline config are versioned files, not tribal knowledge.
- Weekly backup of the SQLite database file (one file, so a dated copy to cloud storage is enough); the raw collected data is the one thing that cannot be regenerated.

## 9. Known limitations (own these upfront)

- Reddit communities are not representative of the general population.
- The study measures community behavior (what gets posted and repeated), not individual belief or retention.
- Claim-matching errors propagate into every finding; the validation set bounds but does not eliminate this.
- Subreddit ideology labels are a judgment call and must rest on documented justification.
- Fact-check coverage is incomplete: claims that were never professionally checked are invisible to this design.
- The pipeline is not unbiased; it is transparently biased. Every editorial choice is documented and auditable, which is the honest claim the paper makes.

## 10. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Scope creep in the data phase (more platforms, more subreddits) | Hard scope: Reddit plus Community Notes. Nothing else for the paper. |
| Skipping or rushing validation | Precision target is a gate. No analysis runs until it is met. |
| Reddit API rate limits slowing ingestion | Start ingestion in week 1; let it run continuously while building later stages. |
| School-year time crunch | All heavy engineering is finished by September; fall work is batch runs and review. |
| Politically charged findings drawing methodological attack | Rigor, symmetry reporting, published benchmark, and explicit limitations. |

## 11. Deliverables

1. Research paper (methods, findings, limitations), completed February–March 2027.
2. Open-source pipeline repository on GitHub with documentation, the decisions log, and the validation benchmark.
3. Collected dataset and analysis code, released to the extent platform terms allow.

## 12. Presentation framing

The same project supports two emphases, controlled by the abstract and title:

- **Methods-first:** "A claim-matching pipeline for measuring misinformation persistence across online communities" — the framing for CS/DS contexts.
- **Findings-first:** "How partisan communities retain debunked claims" — the framing for general audiences.

Both are true descriptions of the same work.
