# Partisan Persistence

**What do people actually do with fact-checks?**

A research project on how fact-check citations function in online conversation, and what that
looks like once it can be measured at scale rather than by hand.

> **Status, September 2026.** The project's venue and design have changed twice. The current
> direction was adopted on 2026-09-27, subject to a short pilot (R1) whose failure conditions are
> written down in advance. `docs/START-HERE.md` says exactly what is decided and what is still
> open.

## The idea

People correct each other online by linking to fact-checking sites. Snopes, PolitiFact, and a
long tail of others get pasted into arguments thousands of times a day. This practice has a name
in the literature: snoping.

The interesting part is that a link to a fact-check is not always a correction. Sometimes it
answers a question someone asked. Sometimes it backs up a claim rather than refuting one.
Sometimes it is thrown into a thread doing no identifiable work at all. In 2020, Parekh, Margolin,
and Ruths hand-labeled roughly 2,125 of these exchanges on Reddit into a six-category typology of
what the citation was doing, found that the mix differs sharply between communities, and reported
that corrections were a minority of uses everywhere they looked.

They labeled all of it by hand, said so in print, and asked for computational tooling to do it at
scale. That tooling still does not exist. Building it is the project.

This started somewhere less academic: a Jubilee debate video where contestants could summon live
fact-checkers mid-argument. The fact-checking itself was less interesting than watching how
differently each side treated the verdict.

## What it would produce

1. **A classifier** for the function of a fact-check citation, evaluated against the human
   agreement ceiling the original annotators reported (Cohen's κ = 0.62). A model in the range of
   0.6 to 0.7 is at that ceiling rather than failing, and the comparison is reported honestly
   either way.
2. **A released corpus and benchmark** for a task that currently has neither.
3. **A measurement that was previously out of reach**: what fact-check use looks like across
   communities and across far more than the original four-month window.

A second, riskier part follows if the first works. The typology's largest category is
"Unspecified," which was not an unexplored phenomenon but a residual bin created when two
categories proved impossible for human coders to separate reliably. Clustering those items and
deriving replacement categories inductively is a real attempt at something trained annotators gave
up on. It is allowed to fail, which is what makes it a result.

## How it is built

Everything is assembled from open models so that every decision the instrument makes can be
inspected. Corpus reconstruction from public archives, then a baseline, then fine-tuned encoders,
then a zero-shot language model for comparison, with per-class results and an error analysis
naming the categories that are genuinely hard.

No black-box AI sits in the evaluation loop. Every source list, threshold, and modeling choice is
logged with a date in `docs/decisions-log.md`. The instrument is not unbiased, because no
fact-checking system is. Its biases are written down, which is a different and more defensible
claim.

## What this is and isn't

**It measures** what a citation is doing in a conversation: correcting, answering, supporting, or
nothing identifiable.

**It does not measure** what anyone privately believes. That needs surveys and human-subjects
research, and it is out of scope. This is behavior, and the paper will say so plainly.

Other limits worth stating up front. The labels the classifier learns from were mostly
single-coded, so it inherits one annotator's idiosyncrasies. A model trained on one election's
language may not generalize across two decades, which is both a threat to the design and possibly
an interesting finding. And the neighboring literature on Twitter is large, so the case for a
Reddit corpus has to rest on the construct being different, the threaded and scored structure
being necessary, and the time span being longer. If those three do not hold together, the project
is a small replication of a bigger literature and should be reconsidered.

## A note on why it looks like this

The original design used Reddit, whose subreddits are close to ideal here: bounded, self-labeled
communities with threaded discussion. In July 2026 that became impossible through official
channels. Reddit now permits research access only through a program requiring university
affiliation, an institutional email address, and an ethics-committee letter, none of which an
independent researcher has.

The project moved to X and its public Community Notes dataset, and a full audit of 2.9 million
notes confirmed that design was viable. Then a literature review in August raised a harder
question than feasibility: whether the resulting paper would say anything a larger existing study
had not already said better. The answer was unclear enough to justify reopening the question,
which is how the current direction arrived.

Both earlier designs are preserved unedited in `docs/archive/`, and the reasoning for every turn
is in the decisions log. An instrument that only works on one platform is hostage to that
platform's policy team, so portability above the ingestion layer is a constraint rather than a
preference.

## Long term

If the research phase works, the instrument becomes the seed of something larger: a transparent
tool that lets anyone check a claim and see why the system reached its verdict, with sources,
evidence, and reasoning included. The Jubilee fact-check button, but one you can open up and
inspect.

## Feedback wanted

This is early and the most useful criticism is the kind that saves months. Specifically:

- **The differentiator.** The case rests on three things at once: function rather than stance,
  threaded and scored discussion rather than flat timelines, and a long time span. Does dropping
  any one of them leave something an existing paper already covers?
- **The ceiling.** The human annotators agreed at κ = 0.62. Is a model that matches that
  interesting, or does the ceiling make the whole exercise unimpressive?
- **The inductive part.** Trained coders failed to separate two categories. Language models are
  documented as unreliable at inductive coding. Is there a version of this that is more than a
  hopeful clustering run?
- **Prior work.** If someone has already done exactly this, I would rather find out now.
