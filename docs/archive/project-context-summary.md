# Project context: Partisan Persistence (misinformation research)

Context summary for this project. Everything in sections up to "Documents that exist" was decided in a prior planning conversation (July 2026) and is preserved as written.

> **The plan changed materially on 2026-07-26/27.** Sections below describe the pre-pivot
> plan. They are kept intact because this document's job is to record how the plan evolved,
> and overwriting it would destroy exactly that. See **"How the plan evolved, part 2"** at
> the end for what changed and why, and `docs/decisions-log.md` for the authoritative
> current design. Anywhere this document and the decisions log disagree, the log wins.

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

## How the plan evolved, part 2 (2026-07-26/27)

**Reddit closed.** Attempting to register a script-type app failed: as of mid-2026 Reddit
permits research use only through the Reddit for Researchers program, which requires
accredited-university affiliation, an application from an institutional email address, an
IRB or equivalent ethics letter, and an institutional sponsor. James has none of these, and
the program's own FAQ prohibits an approved sponsor from sharing source data with a
non-affiliated collaborator — so a mentor would not have solved it. Reddit's Developer
Platform (Devvit) route was checked and is explicitly ruled out by the same policy. This is
a policy wall, not a technical one, and there is no legitimate way around it.

**Three replacements surveyed and rejected.** Bluesky has excellent open access but a
lopsided user base (~60% left-aligned link sharing, ~8% right) and almost no misinformation
(~0.14% questionable domains) — no opposed communities and a near-zero dependent variable.
Mastodon's API is open but many instance policies explicitly prohibit research collection.
YouTube fits the question well but its API terms require stored comment text to be deleted
or refreshed every 30 days, so no longitudinal corpus can be held.

**Adopted design (2026-07-26): X-primary, claim-linked.** The free X Community Notes dataset
identifies which posts carry a correction and when; the paid X API is used only for targeted
lookups of posts the free data already flagged, which avoids the cost of broad search.
Telegram is **deferred, not scope** — a possible second perspective reached through claims
that appear in both venues rather than as a parallel study, with the claim as the linking
unit. **The Telegram decision is triggered by a milestone, not a date** — assess when the
X-leg analysis is finishing (Phase 4 exit) and no further data-science work on it is planned.
The criteria, decision rule, and an anti-drift clause are in the decisions-log entry; the
short version is that "no, this becomes follow-on work" is a good outcome, and letting the
question lapse unanswered is not.

**Two hard constraints discovered by measurement, not assumed.** X pay-per-usage reaches
only a 7-day search window; full-archive search is Enterprise-gated at a reported ~$42k/mo,
so no retrospective corpus design is purchasable. And an audit of 2.9M Community Notes found
median publication lag of ~0.3 days against a ~2-day data-release lag, meaning no
pre-treatment window exists for ~92% of published notes. The before/after design was
therefore replaced with a **treated/control** design: posts whose notes published, versus
posts whose notes were written but never published (~89% of all notes).

**Question, restated.** Does a public correction reduce circulation of a claim, and does
that depend on the claim's political valence and on whether the audience is segregated?
The literature term for the second conditional is *platform affordances*.

**Standing lesson.** The risk that materialized — platform policy closing the primary source
outright — was not on the original risk register. Two constraints now follow from it:
everything above ingestion is written platform-agnostically, and collection starts before
the pipeline is finished, so a future closure costs schedule rather than data.

## Documents that exist

1. `docs/project-information/project-specs/partisan-persistence-project-spec.md` — original spec with the week-by-week plan. Partly superseded; carries section-level void markers.
2. `README.md` — shareable general-audience description with a targeted feedback-request section, for gathering outside opinions.
3. `docs/decisions-log.md` — the authoritative record. Overrides everything else.
4. `docs/community-notes-audit/community-notes-audit.md` and `docs/community-notes-audit/community-notes-audit-results2.md` — what the Community Notes audit did, and what it measured.

## Current status

**2026-07-27.** Repo, schema, and hashing exist. Reddit closed; replacements surveyed. **The
X-primary claim-linked design is ACCEPTED**; Telegram deferred to a Phase 4 exit decision. The
Community Notes audit is complete and forced one design change before adoption. Next: two $5
X API access tests (is `Counts: All` callable on pay-per-usage; does post lookup by ID reach
past 7 days), a clean audit re-run to resolve two data-quality caveats, then start
collection. Spec v2 (`docs/project-information/project-specs/partisan-persistence-project-spec-v2.md`) is the spec of record.
