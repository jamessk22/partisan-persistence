# Partisan Persistence

**What happens to misinformation after it gets debunked?**

A research project measuring whether fact-checks actually reduce the circulation of false claims — and whether the answer depends on the political lean of the community sharing them.

## The idea

Misinformation research has established that false claims spread fast and wide. What's less understood is what happens *after* a claim gets professionally fact-checked. Does it fade? Does it keep circulating anyway? And does a debunked claim survive longer in communities whose politics it flatters?

This project got its start watching a Jubilee debate video where contestants could summon a team of live fact-checkers mid-argument. The interesting part wasn't the fact-checking itself — it was watching how differently each side treated the verdict. That's the question here, measured at scale: not whether people are exposed to misinformation, but what their communities do with it once it's been publicly corrected.

## The questions

1. How common are already-debunked claims in left- and right-leaning online communities?
2. When a claim is fact-checked, does its circulation decay — and does the decay rate differ by community ideology?
3. Do communities reword debunked claims instead of dropping them?
4. Are these patterns symmetric across the political spectrum?

**Working hypothesis:** fact-checks reduce circulation overall, but the effect is weaker in communities whose ideology the claim favors, and rewording partially offsets the decline. If the data shows fact-checks work equally everywhere, that's a finding too.

## How it works

The core of the project is a claim-matching pipeline, built entirely from open models so every decision it makes can be inspected:

1. **Collect** posts from a documented set of left- and right-leaning subreddits (via the official Reddit API) plus X's public Community Notes dataset.
2. **Extract** factual claims from those posts.
3. **Match** each claim against a database of dated professional fact-checks (PolitiFact, Snopes, FactCheck.org) using sentence embeddings and a natural language inference model.
4. **Validate** the matcher against a hand-labeled evaluation set — no analysis runs until matching precision passes 90%.
5. **Analyze** each matched claim as a time series: mentions per community per day, before and after the fact-check date.

A deliberate design choice: no black-box AI in the verification loop. Every source list, threshold, and weighting is logged in a public decisions document. The pipeline isn't unbiased — no fact-checking system is — but its biases are transparent and auditable, which is more than most tools can say.

## What this is and isn't

**It measures:** what communities post and keep reposting — the public life of a claim.

**It doesn't measure:** what individuals privately believe. That would require surveys and human-subjects research, which is out of scope. Community behavior is the proxy, and the paper will say so plainly.

Other limitations: Reddit isn't the general population, claims that were never professionally fact-checked are invisible to this design, and labeling subreddits by ideology is a judgment call (one that gets a written justification, not a vibe).

## Status and plan

- **Summer 2026:** build and validate the pipeline, collect the dataset
- **Fall 2026:** run the analysis
- **Winter 2026–27:** rewording/mutation analysis, then writing
- **Target:** finished paper and open-source pipeline by March 2027


## Long term

If the research phase works, the pipeline becomes the seed of something bigger: a transparent, auditable tool that lets anyone check a claim and see exactly *why* the system reached its verdict — sources, evidence, and reasoning included. Think of the Jubilee fact-check button, but one you can open up and inspect.

## Feedback wanted

This is early. The most useful things to poke at:

- **The design:** is the before/after fact-check comparison a fair way to measure persistence? What confounds am I missing?
- **The communities:** which subreddits would you include or exclude, and why?
- **The framing:** does "transparent by design, biased by admission" hold up, or is there a hole in it?
- **Prior work:** if someone has already done exactly this, I'd rather find out now.