# Project context: Partisan Persistence (misinformation research)

Context summary for this project. Everything below was decided in a prior planning conversation (July 2026).

## Who and why

James, high school student, planning to apply to CS/DS-related college programs. This is a personal research project (not schoolwork). The idea came from a Jubilee debate video with live fact-checkers; the motivating interest is how opposing political ideologies perceive and retain information. Primary goal: publishable research. Long-term goal: turn the pipeline into a transparent consumer fact-checking tool. James uses Ground News and likes it, but wants claim-level (not outlet-level) analysis, and deliberately avoids outsourcing verification to existing AI search products because their bias can't be inspected.

## How the plan evolved

- Original idea: scrape X/Threads/Reddit/news sites and train a supervised true/false classifier.
- Dropped because: scraping X/Threads violates ToS, and text-only truth classifiers learn stylistic proxies, not facts (they fail on calm, well-written lies).
- Considered: claim matching, check-worthiness detection, FEVER-style evidence verification, RAG with an LLM judge.
- Landed on: claim matching as the instrument, powering a community-comparative study of what happens to claims after they're fact-checked. The verification pipeline is the tool; the research question is the persistence analysis.
- Key framing decision: the pipeline is not "unbiased" — it is transparently biased, with every editorial choice (sources, thresholds, weightings) logged in a public decisions document. This auditability is itself a research contribution.
- For college apps: this is computational social science; presentation is controllable (methods-first title for CS/DS audiences, findings-first for general audiences). Making the pipeline an open-source repo with a validation benchmark is the pure-CS artifact.

## Research question

Does exposure to fact-checking affect the circulation of misinformation differently across ideologically opposed online communities?

Sub-questions: (1) baseline prevalence of debunked claims per community, (2) circulation decay after a fact-check, compared by community ideology, (3) reframing — do communities reword debunked claims rather than drop them, (4) symmetry across the political spectrum.

Hypothesis: fact-checks reduce circulation overall, but the effect is weaker in communities whose ideology the claim favors, with reframing partially offsetting decay. A null result is also a real finding.

## Data sources

- Reddit (official API via PRAW) — primary. 3–5 left-leaning and 3–5 right-leaning subreddits, anchored by r/politics and r/conservative, with a written ideology-labeling justification.
- X Community Notes public dataset — secondary.
- ClaimReview fact-checks (PolitiFact, Snopes, FactCheck.org) via the Google Fact Check Tools API — ground truth. Fact-check publication dates are critical; the whole design is before/after the debunk.
- No ToS-violating scraping anywhere.

## Architecture (5 stages, all Python, one SQLite database file)

1. Ingestion — PRAW for Reddit, requests for fact-checks/Community Notes, into SQLite. Author names hashed at ingestion.
2. Claim extraction — rule-based v1 (spaCy segmentation + heuristics), upgrade only if validation demands.
3. Embedding + retrieval — sentence-transformers (all-mpnet-base-v2), FAISS index over fact-check embeddings, top-5 candidates above a 0.6 cosine floor (tunable).
4. Match verification — DeBERTa-v3 NLI model (FEVER-trained HF checkpoint), bidirectional entailment to confirm same-claim matches.
5. Analysis layer — time series of mentions per claim per community per day, aligned to fact-check date.

Modeling decision: fine-tune existing open models, not train from scratch (standard practice; effort goes to pipeline, validation, analysis).

Stack note: originally planned around MariaDB + Node/Express (a school stack James no longer has access to); switched to Python + SQLite end to end. James uses sqlite3 in personal projects. The Reddit API is plain REST — no JavaScript needed despite the docs' JS examples.

## Validation (non-negotiable gate)

Hand-label 300+ candidate matches (stratified across similarity scores) via a small Streamlit or terminal labeling tool, with a written rubric. Precision must reach ≥ 90% before any analysis runs. Then freeze the pipeline config; analysis only runs on the frozen version. The labeled set ships as a public benchmark.

## Timeline

- Weeks 1–2 (mid–late July 2026): Reddit ingestion + SQLite schema; fact-check corpus with normalized verdict scale; Community Notes load; subreddit justification doc; decisions log started. Study window: trailing ~12 months + everything collected forward (Reddit API can't backfill arbitrarily).
- Weeks 3–4 (early Aug): extraction, embeddings, FAISS retrieval, NLI stage, first end-to-end run.
- Weeks 5–6 (late Aug): evaluation set, tune to ≥ 90% precision, freeze config. Summer exit criteria: validated pipeline + collected dataset.
- Sept–Dec (3–5 hrs/wk): time-series build, decay analysis (interrupted time-series regression), symmetry + robustness checks, reframing clustering (HDBSCAN over claim embeddings).
- Jan–Mar 2027: writing (methods + limitations first), repo cleanup, done by end of March.

Biggest flagged risks: scope creep in the data phase (hard scope: Reddit + Community Notes only), and the temptation to skip validation.

## Stated limitations (owned upfront)

Reddit isn't representative of the general population; the study measures community behavior, not individual belief; matcher errors propagate (bounded by the validation set); subreddit ideology labels are a documented judgment call; never-fact-checked claims are invisible to the design; the pipeline is transparently biased, not unbiased.

## Documents that exist

1. misinformation-persistence-project-spec.md — full spec with the detailed week-by-week implementation plan (Python/SQLite version).
2. README.md — shareable general-audience description with a targeted feedback-request section, for gathering outside opinions.

## Current status

Planning complete, nothing built yet. Next concrete step: Reddit API registration and the SQLite schema (week 1).
