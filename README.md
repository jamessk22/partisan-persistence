# Partisan Persistence

**What do people actually do with fact-checks?**

A research project on what fact-check links are doing when people paste them into online
arguments, and what that looks like once a program can sort them instead of a person reading
each one.

**Current status and next step:** [`docs/START-HERE.md`](docs/START-HERE.md)

## The idea

People correct each other online by linking to fact-checking sites such as Snopes and
PolitiFact. Researchers call this *snoping*.

A link to a fact-check is not always a correction. Sometimes it answers a question someone
asked. Sometimes it backs up a claim. Sometimes it sits in a thread doing nothing you can name.
In 2020, Parekh, Margolin, and Ruths read roughly 2,125 of these exchanges on Reddit by hand and
sorted them into six categories by what the link was doing. They found the mix differs between
communities, and that corrections were a minority of uses everywhere they looked.

They did all of it by hand, said so in the paper, and said a program was needed to do this
sorting at scale. As far as I can find, nobody has built one. Building it is the project.

## What it will produce

1. **A program that sorts fact-check links by what they are doing**, checked against labels made
   by people. When two people labeled the same items in the original study, their agreement
   score was 0.62 on a scale where 0 is chance and 1 is perfect. That number is a reference
   point, not the bar: it comes from only 100 items and someone else's rules. The bar is how
   well two people agree using this project's own rules, measured on this project's data.
2. **A labeled data set** for a task that does not have one.
3. **A measurement over more data than anyone could read by hand**: how fact-check links are
   used across more communities and more years than the original four months.

## How it is built

Five stages, in order.

1. **Pilot.** A small test of whether the project can work before most of the hours are spent.
2. **Data set.** Collect the Reddit data from a public archive, find every fact-check link, and
   pair it with the post or comment it replied to.
3. **Labels.** Label enough pairs by hand to teach and test a program, with a second person
   labeling some of them so agreement can be measured.
4. **Classifier.** Train programs to do the labeling and compare them against the human labels:
   a simple word-count method, a small language model trained on the labels, and a large AI
   model given only the written rules.
5. **Paper.** Write it up.

The original study also had a catch-all "Unspecified" category. Rebuilding it into something
more useful is set aside for now.

## What this is and isn't

**It measures** what a link is doing in a conversation: correcting, answering, supporting, or
nothing identifiable.

**It does not measure** what anyone believes. That takes surveys and research with human
subjects. This is behavior, and the paper will say so.

## Limits

- Most items in the original study were labeled by only one person each, so those labels were
  never checked by a second reader. A program trained on labels like that picks up the labeler's
  habits.
- A program taught on one election's language may not work on other years.
- A lot of related research exists on Twitter. The case for this project is that it studies a
  different thing (what the link is doing), in threaded and voted-on discussions, over a longer
  span. If those do not hold together, it is a small repeat of bigger studies.

## How it got here

The first design used Reddit's official data access. In July 2026 that turned out to require a
university affiliation, which an independent researcher does not have. The project moved to X
and its public Community Notes data, and an audit of 2.9 million notes showed that design could
work. A literature review in August then raised a harder question: whether the result would say
anything larger studies had not already said. That led to the current direction, which uses
public Reddit archives. Both earlier designs are preserved in `docs/archive/`.

The idea started with a Jubilee debate video where contestants could call on live fact-checkers
mid-argument. Each side treated the verdict very differently. The earlier design aimed at a
transparent tool for checking claims, and this direction does not build that.

## How AI is used

Claude builds the code that downloads, cleans, and stores the data. I make the decisions, do the
labeling, and write the code and the text the paper has to justify. Every decision is dated in
[`docs/decisions-log.md`](docs/decisions-log.md).

The program is not unbiased, because no system for judging text is. Its choices are written down
where anyone can check them, which is a claim I can defend.

## Feedback wanted

- **Is the difference real?** The case rests on three things together: what the link is doing
  rather than which side it takes, threaded and voted-on discussion, and a long time span. Does
  dropping one leave something an existing paper already covers?
- **Is matching human agreement interesting?** Is a program that agrees with people about as
  well as two people agree with each other worth a paper?
- **Prior work.** If someone has already done this, I would rather find out now.
