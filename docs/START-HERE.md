# START HERE

The one place to see where this project stands and what to do next.

**Last updated: 2026-12-30.** Status is written here and nowhere else. If another file disagrees
with this one about status, this file is right. For decisions, `decisions-log.md` is right.

---

## Your next step

1. **Finish Pilot Block 4, then start Block 5.** The 100 pairs are sampled and ready to label. Count
   how many targets are still readable (stop condition 1b) and fill in section 1b of
   `pilot/results.md`. Then label in 30–45 minute sittings with
   `.venv/bin/python scripts/r1_label.py`, and back up the labels after each one.
2. **Read the two nearest papers** (about 2 hours, any time): PNAS Nexus pgad018 (Bond &
   Garrett) and "Why They Link" (arXiv:2601.17601). Claude's read is that neither does what this
   project does. You should be able to say why in your own words. In Bond & Garrett, read the
   methods closely: it is the study this project would test (see "Why it matters" below).
3. **Optional: a narrower question to the authors.** Ask Ruths how links were matched and whether
   repeated comments were dropped, or for the snope IDs alone. It is a smaller ask than the
   labels. Not decided (log 2026-12-29).

**Claude's next step:** nothing pending on the pipeline. The target lookup and sampling code was reviewed 2026-12-30. Review your 1b count when you write it.

---

## The project in five sentences

People paste links to fact-checking sites (Snopes, PolitiFact) into online arguments. A 2020
paper by Parekh, Margolin & Ruths read about 2,100 of these on Reddit by hand and sorted them by
what the link was doing: correcting someone, answering a question, and so on. They found that
most were not corrections, and they said a program was needed to do this sorting at scale. This
project builds that program, checks it against human labels, and uses it on more data than they
could read by hand. The paper's main result is how closely the program agrees with people.

Full reasoning: `direction.md`.

### Why it matters (proposed 2026-11-09, not yet decided)

Several larger studies use a shortcut: they count replies that link to a fact-checking site and
assume the link says something about the post being replied to. Either the reply is a
correction, or the linked article's verdict applies to the post. None of them checked what the
reply was doing. This project's program can measure how often the shortcut is wrong, and whether
a published result still holds once it is fixed.

The study to test is Bond & Garrett (2023), which uses Reddit and the same fact-check sites for
2016–2018. Nothing about the stages changes. What changes is the data the finished program is
used on, which is decision E. Details: `prior-work/scan-2026-11-09.md`.

---

## The stages

Older documents call these R1–R4. The names below replace those labels.

| Stage | What it is | Who | Done when | Status |
|---|---|---|---|---|
| **1. Pilot** (was R1) | A small test of whether the project can work, before spending 100+ hours on it | You, with Claude's help | The four stop conditions below are each marked pass or fail, and the log says go or stop | **Started; Blocks 1–3 done. Stop condition 1a failed and the log says continue (2026-12-29). Block 4's lookup and sample are done; the 1b count and labeling (Block 5) are next** |
| **2. Data set** (was R2) | Download the Reddit data, find every fact-check link, and pair it with what it replied to | Claude builds the pipeline; you decide what counts | A documented data set with counts by community and month | Planned, not built |
| **3. Labels** | Label enough pairs by hand to train and test a program, with a second person labeling some of them | You, plus a second labeler | Labeled set finished, and agreement between the two labelers measured | Not started |
| **4. Classifier** (was R3) | Train programs to do the labeling and compare them: a simple baseline, a fine-tuned model, and a large AI model given only the rules | You write this code | One table comparing all of them against the human labels | Not started |
| **5. Paper** | Write it up | You | A draft a researcher in the field has read | Not started |
| *Parked* (was R4) | Rebuild the catch-all "Unspecified" category | — | — | Set aside. See decision F |

### Stage 1's four stop conditions

Written into the log on 2026-09-27 as "kill criteria"; 1 and 3 reworded 2026-12-18. If any one
fails, the direction gets reconsidered before Stage 2.

1. **Can their data be rebuilt?** The gap between your snope count and Parekh's r/politics
   count must be explained: name each difference in counting rules, and the part no named
   difference accounts for must be no more than 20% of their count. At least 80% of the comments
   being replied to should still be readable.
2. **Can you label fast enough?** Three minutes or less per item, after the first 25.
3. **Does an AI model already do this with no training?** You relabel 30 Pilot items a few days
   later without seeing your first labels. If the model's agreement with you on those 30 is
   within 0.10 of your agreement with yourself, or above it, the plan for Stage 4 changes.
4. **Has someone already done it?** Checked by reading the two papers in next step 2.

**Results so far.** 1a failed on 2026-12-29: 10,120 snopes against Parekh's 8,084, and none of the
gap could be explained from their paper. The log entry of that date continues the direction and
says why. 1b, 2, 3 and 4 are not tested yet. Numbers: `pilot/results.md`.

Detailed steps: `plans/week-03-r1-pilot.md`, Blocks 2–7.

### Target dates

Proposed by the 2026-11-09 audit. Targets, not commitments.

| By | What | The number it produces |
|---|---|---|
| December 18 (missed) | Stage 1 finished | Your labeling speed, and a first agreement score between you and an AI model |
| January 23 | Stage 3 well under way, plus the simple baseline from Stage 4 | Agreement between you and a second labeler |
| A date set by the venue you choose | Stages 4 and 5 | The comparison table that is the paper |

---

## Where things stand

- **Code:** the Stage 2 pipeline is built and tested (`src/pp/arctic_fetch.py`, `arctic_clean.py`,
  `corpus_report.py`; 285 tests). It passed the match test on 2026-11-26 (log entry of that date).
  Your Pilot code so far: the link matcher and snope extraction (`src/pp/snopes.py`, tests in
  `tests/test_snopes.py`), the target lookup and sampling (`src/pp/pairs.py`), and two counting
  scripts in `scripts/`. Claude built the labeling script, `scripts/r1_label.py`.
- **Data on your Mac:** the full r/politics corpus for September–December 2016: 8,498,478 comments
  and 159,399 posts, collected 2026-11-26 to 2026-11-28 and verified on this Mac. It is in
  `data/corpus/arctic_shift/`, with the author-hashed archive (809 MB) in `data/archive/`. Its
  manifest was reviewed by you on 2026-12-18. The old browser-tool files, superseded by
  decision C, have been deleted from `data/raw/`; only the Community Notes snapshot is left.
- **The snope count (stop condition 1a, 2026-12-29):** your rule finds 10,120 snopes against
  Parekh's 8,084, a gap of 25.2%. Their paper does not say how they counted, so none of the gap
  is explained and 1a failed. The number of posts matches theirs to within 0.02%. A rough check by
  Claude (not a result) found that your link rule being loose explains at most 189 of the 2,036.
  Parekh's method may have missed links that yours finds, but that can't be checked. The cause is
  unknown. The log says continue. Your snopes and theirs are different sets of comments, so any
  comparison with their numbers carries that caveat.
- **Readable targets (stop condition 1b):** not measured yet. A rough check on the old files
  (Claude, 2026-11-09, not a result) put it at 94%. Your copy has about twice the deleted text
  Parekh's had, so expect it lower. Your count for section 1b of `pilot/results.md` gives the real
  number.
- **Labels from the original authors:** asked on 2026-09-25, followed up, no reply. Plan on
  labeling everything yourself.
- **Who writes what:** decided 2026-11-09. Claude builds the data pipelines. You write the code
  the paper has to justify. See "How we work."

---

## Decisions waiting on you

Each has a recommended answer from the audit. A–D and J are decided. The rest can wait until the
stage named.

| | Question | Recommended | Needed before |
|---|---|---|---|
| ~~A~~ | ~~Usernames inside comment text~~ | **Decided 2026-11-26:** left as written, never released | — |
| ~~B~~ | ~~Delete the raw downloads or keep a compressed copy?~~ | **Decided 2026-11-26:** keep a zstd copy with `author` hashed (about 1 GB) | — |
| ~~C~~ | ~~Run Stage 1 on the old browser-tool files, or on the new corpus?~~ | **Decided 2026-12-18:** the new corpus | — |
| ~~D~~ | ~~Reword stop conditions 1 and 3?~~ | **Decided 2026-12-18:** reworded as in "Stage 1's four stop conditions" above | — |
| **E** | Which communities and which years go in the final data set, and what the finished program is used on? | Political Reddit posts, 2016–2018, matching Bond & Garrett, so the program can test their result. This replaces "cover many years." Logged PENDING 2026-11-09 | Stage 2 at full size |
| **F** | Drop the "Unspecified" rebuild from this paper? | Yes. It becomes future work | Any time |
| **G** | The pass bar the classifier must clear before any analysis (hard rule 1) | Decided 2026-11-26: it is set against your own two-labeler agreement, not 0.62. Still open: the actual numbers, an agreement bar plus how accurately it finds Corrections, set once Stage 3 measures your agreement | Stage 4 |
| **H** | Where to submit, and who in the field reads the draft | Pick a venue early. Its deadline replaces the soft deadlines | Stage 3 |
| **I** | Does sending comment text to an AI company's model (the Pilot's zero-shot run, Block 6) count as releasing it? Left open by the 2026-11-26 entry on usernames in comment text | Not a release if the provider's terms say API inputs are not used for training; log which provider and its terms. Otherwise, run an open model on your own machine | Stage 1, Block 6 |
| ~~J~~ | ~~Are repeated comments counted once when the 100 Pilot pairs are sampled?~~ | **Decided 2026-12-30:** all kept for the Pilot; write down how many repeats land in the sample. Stage 2 is decided separately | — |

---

## Risks to know about

- **Access to the data is shrinking.** On 2026-11-09 two Academic Torrents pages for bulk Reddit
  archives returned "not found": the per-community files and the full 2005–2025 archive. Monthly
  files for 2026 were still listed. The Arctic Shift API is the working route, which is a reason
  to collect soon.
- **Claude can now reach Arctic Shift from its workspace** (checked 2026-11-26; it could not on
  2026-11-09). Claude can run the short match test itself. The overnight downloads still run on
  your Mac, because a Claude session doesn't stay open overnight.
- **Backups.** The secret key used to scramble usernames is saved in your password manager. The
  corpus and the archive have no backup copy yet (hard rule 7). Back up your labels after every
  sitting.
- **Hours.** Two earlier plans delivered about 5 of 43 planned hours. Plan each period at half the
  hours you expect.

---

## Words used in this project

If a document uses a term that is not here, that is a mistake in the document.

**The research**

- **Snope** — a comment that links to a fact-checking site. The word comes from the literature.
- **Target** — the post or comment the snope is replying to.
- **Pair** — one target plus the snope that answers it. One pair is one item to label.
- **Typology** — the set of categories. Parekh's has six, each describing what the snope is doing.
- **Codebook** — the written rules for choosing a category. It exists so two people reading the
  same pair would choose the same one.
- **Label** (also "annotate" or "code") — read a pair and assign it a category by hand.
- **Instrument** — the measuring tool. Here, the program that assigns categories.
  "Instrument-primary" means the paper's main result is that the tool works, not what it finds.
- **Corpus** — the whole collection of text being studied.
- **Shortcut** (researchers say "proxy") — a stand-in measurement: counting something easy to
  count in place of the thing you care about. Here, counting replies with a fact-check link in
  place of reading what each reply does.
- **Evaluate vs. apply** — to evaluate the program is to score it against human labels. To apply
  it is to run it on new data once it has passed. Some labels have to come from the data it will
  be applied to, or the score says nothing about that data.

**Measuring agreement**

- **Agreement** — how often two labelers pick the same category for the same items.
- **Kappa (κ)** — an agreement score with luck removed. 0 means no better than chance, 1 means
  perfect. It is used instead of a plain percentage because when one category is very common, two
  people agree often by accident.
- **Human–human κ** — κ between two people. Yours, measured in Stage 3, is the bar the program
  is judged against. Parekh reported 0.62 for their coders; it is reported beside yours as a
  reference, not used as the bar (log 2026-11-26).
- **Model–human κ** — κ between a program's labels and a person's. This is the paper's main
  number, shown beside the human–human one.
- **Double-code** — two people label the same items without seeing each other's answers. It is
  the only way to get a human–human κ.
- **Ceiling** — the best score that is realistic. Here, your own human–human κ. A program that
  agrees with one labeler more than the two labelers agree with each other has probably learned
  that labeler's habits.

**Building the program**

- **Classifier** — a program that assigns a category to each item.
- **Baseline** — the simplest method that could work, run first so every fancier method has a
  number to beat.
- **TF-IDF baseline** — a baseline that turns each text into word counts, with rare words
  weighted more, and fits a simple model on them. It understands nothing about meaning. If a
  language model cannot beat word counts, something is wrong with the data or the setup.
- **Encoder** (BERT, RoBERTa, DistilBERT) — a small language model that reads text and outputs a
  category. Small enough to train on a free cloud notebook.
- **Fine-tune** — take an existing model and adjust it on your labeled examples so it learns your
  categories. The opposite of training from scratch.
- **Zero-shot** — giving a large AI model only the category definitions, with no examples to
  learn from, and asking it to label.
- **Evaluation set** (also "held-out set") — labeled items the program never sees while
  learning, used only to score it. Scoring on items it trained on would measure memorizing.
- **Precision** — of the items the program called category X, the share that are X.
- **Recall** — of the items that are X, the share the program found.
- **F1** — one number combining precision and recall for a category.
- **Macro-F1** — the average of F1 across all categories, each counted equally. It stops a good
  score on the biggest category from hiding failure on the small ones.
- **Validation gate** — hard rule 1: no analysis until the classifier clears a bar set in advance
  on the evaluation set.

**The data**

- **Arctic Shift** — a volunteer-run public archive of Reddit, and this project's data source.
- **Pipeline** — the code that downloads, cleans, and stores the data.
- **Hash** (also "pseudonymize") — replace each username with a scrambled code. The same user
  always gets the same code, and it cannot be reversed without a secret key.
- **Parquet** — a compact file format for tables.
- **Kill criteria** — the stop conditions listed under Stage 1.

---

## How we work

Decided 2026-11-09 (see the log entry of that date).

- **You:** the decisions, the codebook, the labeling, and the code the paper has to justify: what
  counts as a snope, how items are sampled, how results are scored, and the classifiers. The
  paper's writing is yours.
- **Claude:** the pipelines (download, clean, store), helper tools, and tests. Claude also
  explains, critiques, and pushes back. You review what Claude builds and should be able to say
  what each piece does.
- **Plain language.** Documents are written so you could explain them to someone else. A new
  term gets a line in the word list above before it is used.
- **This file is updated at the end of every working session,** and it is the only file that
  carries status.

---

## Where everything lives

| File | What it is |
|---|---|
| `docs/START-HERE.md` | This file: status, next step, stages, word list |
| `docs/decisions-log.md` | Dated record of every decision. Outranks everything else |
| `docs/direction.md` | The research design and the reasoning behind it |
| `docs/pilot/codebook.md` | The labeling rules |
| `docs/plans/week-03-r1-pilot.md` | Detailed steps for Stage 1 |
| `docs/plans/r1-arctic-fetch.md` | The specification for the data pipeline, which Claude builds from |
| `docs/reading-list.md` | What to read, in order, with notes |
| `docs/prior-work/` | Searches for work that overlaps this project |
| `docs/research-question-criteria.md` | The tests a research question has to pass |
| `docs/archive/` | Old designs and old versions. Do not plan from it |
| `CLAUDE.md` | Standing rules for any AI session in this folder |

Outside the repo, on claude.ai: the **Partisan Persistence Roadmap** (the stages in more detail,
with what to learn before each) and the **Full Project Audit** of 2026-11-09.
