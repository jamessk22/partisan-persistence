# Partisan Persistence

**What happens to misinformation after it gets debunked?**

A research project measuring whether fact-checks actually reduce the circulation of false claims — and whether the answer depends on the kind of space the claim is circulating in.

## The idea

Misinformation research has established that false claims spread fast and wide. What's less understood is what happens *after* a claim gets publicly corrected. Does it fade? Does it keep circulating anyway? And does that depend on whether the correction lands in a space where opposing sides can see each other, or in one where they can't?

This project got its start watching a Jubilee debate video where contestants could summon a team of live fact-checkers mid-argument. The interesting part wasn't the fact-checking itself — it was watching how differently each side treated the verdict. That's the question here, measured at scale: not whether people are exposed to misinformation, but what happens to a claim once it's been publicly corrected.

## The questions

1. When a post is publicly corrected, does engagement with it slow — compared to similar posts that were flagged but never corrected?
2. Do corrected claims resurface later on new posts, in new wording?
3. Does the political valence of a claim predict how effective the correction is?
4. Does any of this change in a segregated space, where a correction has to travel in from outside rather than appearing attached to the claim?

**Working hypothesis:** corrections reduce circulation overall, but the effect is weaker for claims that flatter the audience's politics, and re-posting in new wording partially offsets the decline. If the data shows corrections work equally everywhere, that's a finding too.

## How it works

The core of the project is a claim-matching pipeline, built entirely from open models so every decision it makes can be inspected:

1. **Identify** corrected posts using X's public Community Notes dataset — 2.9M notes, free, with timestamps for when each correction became publicly visible.
2. **Track** what happens next. Posts that received a *published* note are compared against posts that received a note someone wrote but that never became public. Both were flagged by a human as misleading; only one got the visible correction.
3. **Extract** factual claims from the posts.
4. **Match** each claim against a database of dated professional fact-checks (PolitiFact, Snopes, FactCheck.org) using sentence embeddings and a natural language inference model — and against every other claim in the corpus, to catch the same claim resurfacing in new wording.
5. **Validate** the matcher against a hand-labeled evaluation set — no analysis runs until matching precision passes 90%.

A deliberate design choice: no black-box AI in the verification loop. Every source list, threshold, and weighting is logged in a public decisions document. The pipeline isn't unbiased — no fact-checking system is — but its biases are transparent and auditable, which is more than most tools can say.

## What this is and isn't

**It measures:** what gets posted and reposted — the public life of a claim.

**It doesn't measure:** what individuals privately believe. That would require surveys and human-subjects research, which is out of scope. Public behavior is the proxy, and the paper will say so plainly.

Other limitations: X isn't the general population, claims that were never fact-checked or noted are invisible to this design, and classifying claims by political valence is a judgment call — one that gets a written justification and an external, citable source, not a vibe.

## A note on why it's built this way

The original design used Reddit, whose subreddits are close to ideal for this: bounded, self-labeled communities with threaded discussion. In July 2026 that turned out to be impossible. Reddit now permits research access only through a program requiring university affiliation, an institutional email address, and an ethics-committee letter — none of which an independent researcher has.

That constraint is documented in full in the decisions log, and it ended up shaping the project rather than just delaying it. An instrument that only works on one platform is hostage to that platform's policy team. This one is built to be portable, and the reason is written down.

## Status and plan

- **Summer 2026:** start collection immediately; build and validate the pipeline alongside it
- **Fall 2026:** continue collection, run the analysis
- **Winter 2026–27:** resurfacing/mutation analysis, then writing
- **Target:** finished paper and open-source pipeline by March 2027

Collection starts before the pipeline is finished, deliberately. Code can be written in February; data from August cannot be collected in February.


## Long term

If the research phase works, the pipeline becomes the seed of something bigger: a transparent, auditable tool that lets anyone check a claim and see exactly *why* the system reached its verdict — sources, evidence, and reasoning included. Think of the Jubilee fact-check button, but one you can open up and inspect.

## Feedback wanted

This is early. The most useful things to poke at:

- **The comparison:** is "note written but never published" a fair control group for "note published"? What makes those two groups differ other than the correction itself?
- **The measure:** engagement on a post is a crude proxy for a claim circulating. What would you use instead, given no access to historical search?
- **The framing:** does "transparent by design, biased by admission" hold up, or is there a hole in it?
- **Prior work:** if someone has already done exactly this, I'd rather find out now.