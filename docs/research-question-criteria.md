# Research question criteria

Written 2026-08-06, during the project reassessment; absorbed the earlier `question-criteria.md`
(now `archive/question-criteria-superseded.md`) on 2026-09-14. The standard a candidate research question
has to meet before it gets built on.

This exists because the last design drifted — the question changed shape during the Reddit→X
pivot without anyone writing down that it had. A question that passes everything below is one
you can notice yourself drifting away from.

---

## Step zero — pick ONE primary contribution

**This is the step whose absence caused the drift.**

The previous `CLAUDE.md` named two co-equal contributions: the pipeline as an open-source
artifact, *and* the analysis as the research contribution. When the venue collapsed, there was no
single thing the design was obligated to protect, so both quietly deformed to fit whatever data
remained.

Pick one. The other becomes its demonstration.

| | **Instrument-primary** | **Finding-primary** |
|---|---|---|
| The contribution is | a capability that did not exist | a fact about the world |
| The other half is | a demonstration that it works | infrastructure, only needs to be good enough |
| Judged by | task, baseline, evaluation | identification, and whether the result is new |
| A crowded literature | matters less — the gap is a missing capability | matters a lot — novelty is the whole game |
| Home venues | ML/NLP/web conferences, shared tasks | comp. social science, poli-sci, general science |

Given the stated interest in CS / data science / ML rather than political science,
**instrument-primary is the likelier fit** — but that is a decision to make explicitly and log,
not to inherit from this table.

---

## Fill every slot

Blank slots are where drift enters. If a slot cannot be filled, the question is not ready.

### If instrument-primary

1. **Task** — stated in the field's own vocabulary. Is it already a named task? If yes, which
   benchmark and which shared task?

   A **task** in ML is not "what my program does." It is a standardized problem definition — a
   specified input, a specified output, a dataset that instantiates it, and an agreed metric —
   which exists so two different systems can be compared. Tasks are the unit in which ML
   contributions are measured. Your project is an *application*; the pipeline is a *composition
   of tasks*.

   Naming it correctly buys three things: the right literature search terms, **the baseline set
   for free** (slot 4 is answered by slot 1, not independently), and credibility with a reviewer
   who will otherwise assume you don't know the field.

   **Translation table** (verified against CLEF CheckThat! lab overviews, 2026-08-06):

   | Informal phrasing | Field's term |
   |---|---|
   | find sentences worth checking | **check-worthiness estimation** (CheckThat! Task 1) |
   | pull the claim out of a messy post | **claim extraction / claim span identification**; **claim normalization** (a named task as of CheckThat! 2025) |
   | find things making the same claim as this fact-check | **verified claim retrieval** / detecting previously fact-checked claims (CheckThat! Task 2) |
   | check the post really asserts the claim | **textual entailment / NLI**; verdict stage is **claim verification** |
   | sentence-transformers + FAISS, then check top hits | **dense retrieval** with a **bi-encoder**, then **cross-encoder re-ranking** |
   | how much misinformation never gets checked | **no established name** — closest is coverage / prevalence estimation |

   Metrics follow from the names: MAP and precision@k for ranking stages, F1 for classification.

   **Direction matters.** CheckThat! Task 2 runs *claim → fact-check database* ("has this been
   checked before?"). The direction this project needs is the inverse — *fact-check → post
   corpus* ("find everything asserting this checked claim"). Same similarity machinery, different
   corpus, materially harder evaluation: precision@k over a curated fact-check set is a much
   easier problem than recall over millions of posts. Say which direction you mean.

   **If there is no name**, defining the task is itself a contribution — that is what FEVER and
   AVeriTeC did — but the bar is higher: argue why existing formulations don't cover it, and
   build the evaluation yourself, because no benchmark exists to borrow. Note that the one row
   above with no name is also the one Slaughter et al. flagged as blocking their coverage
   measurement.
2. **Input → output** — one concrete worked example, end to end. Actual text in, actual output.
3. **Ground truth** — where do labels come from, and who produces them? **Usually the binding
   constraint.** If you cannot label it you cannot evaluate it, and without evaluation there is
   no ML contribution — only a program.
4. **Baseline** — what do you beat, or what do you do that nothing currently does?
5. **Metric and claim** — fill in one of these:
   - "___ % better than ___ at ___, measured by ___."
   - "Enables measurement of ___, which was previously infeasible because ___."

### If finding-primary

1. **Unit** — what is one row in the data? A post, a claim, a claim-community pair? This single
   choice determines the entire project.
2. **Exposure** — what varies across units, and does it vary for reasons unrelated to the outcome?
3. **Comparison** — compared to what? Name the counterfactual explicitly.
4. **Outcome** — what number moves, measured how, over what window?
5. **Moderator** — does the effect differ by something? (Where "differently across communities"
   would live.)

---

## Then five tests

A candidate must pass all five.

1. **Answerable.** Write the result as a sentence with a blank in it — *"A published correction
   reduced ___ by ___ % relative to ___"* or *"The matcher achieved ___ precision at ___ recall
   on ___."* If you cannot produce the blank, you have a topic, not a question.

2. **Symmetric.** Is the negative result publishable? For findings, is the null as interesting as
   the effect? For methods, "this task is harder than assumed, and here is evidence" is a real
   contribution — see *Missing Counter-Evidence Renders NLP Fact-Checking Unrealistic*. If only
   one outcome is worth writing up, you will be tempted to find it.

3. **Feasible.** Data, budget, calendar — **and labels.** Labels are the constraint most often
   discovered too late.

4. **Increment.** What does the world know, or have, afterward that it did not before? Not "has
   anyone touched this." Replication passes this test when the replication is credible enough to
   move someone's confidence; extension usually passes it more cheaply. Note the asymmetry: a
   weaker replication of a stronger study gets absorbed either way — agreement credits the
   original, disagreement is blamed on your method.

5. **Solo-scoped.** Doable by one person, with no institutional affiliation, no lab compute, no
   research assistants, inside the calendar. This filter is real and it eliminates otherwise good
   questions — including anything requiring Meta Content Library, X full-archive search, or
   several thousand hand-labeled items.

---

## Then four construct checks

Folded in from the earlier `question-criteria.md` (2026-07-28), now
`archive/question-criteria-superseded.md`. These are the
tests that catch a question which passes all five above and is still wrong.

### Construct validity — is the measure the thing it is named after?

The trap that has caught this project twice:

- An **inferred cluster** is not a **community**. A subreddit has members, moderators, norms, and
  a name participants recognize. A graph partition is a statistical artifact.
- **Appreciation of a fact-check** (upvotes on the correction) is not **continued circulation of
  the claim**.
- **Engagement suppression** is not **persuasion**. A note can crush reach via downranking while
  changing nobody's mind.

For each construct in the question, write the sentence: *"I claim to be measuring X. I am actually
observing Y. The gap between them is Z, and here is why Z is acceptable."* If that sentence cannot
be finished, the question is not ready.

### Validatable — is there ground truth?

Every instrument needs a hand-labeled evaluation set and a precision bar. So: **can a human look
at one row and say whether the instrument got it right?**

- Claim matching: yes. A person can judge whether a post asserts a given claim.
- Community membership on a platform without communities: no. There is no fact of the matter.

An instrument that cannot be validated cannot appear in a project whose contribution is
auditability.

### Scope discipline — one new instrument, not two

Every additional instrument needs its own validation set, its own precision gate, and its own
defense. If a candidate requires building two things that do not exist yet, it is not a question,
it is two projects.

### So what — who changes their mind?

Name an actual person or role who changes what they believe or what they do because of the answer:
a platform designer, a fact-checking organization, a researcher who would build on it.

Worth knowing for framing: **platforms have been retreating from fact-checking commitments since
early 2025.** That cuts both ways. It raises the stakes, and it means the audience may be arguing
about whether to keep something rather than whether to build it.

---

## Two standing rules

**Fill the outcome or metric slot FIRST**, before anything else, as something you can literally
observe or compute. Then read the question back and check that you still care about it.

This is the guardrail against the specific failure that already happened once. The motivation
here is about **belief** — people refusing to update when corrected. Almost everything obtainable
from platform data is **behavior** — spread, engagement, reposts. Those are different things, and
one can move without the other. Writing the outcome first makes it impossible to slide from one
to the other without noticing.

**Every slot must be defensible, not merely filled.** If a slot holds something you would have to
look up to justify, it is not yours yet. The test is whether you can answer "why that and not the
obvious alternative?" out loud, without notes.

---

## Two warnings about using this

**A question that arrives already passing every test should be treated as suspicious.** It
probably means the tests were applied loosely, or the question came from somewhere other than your
own reasoning.

**Expect most candidates to fail.** Three honest candidates where two die is a good outcome; the
survivor is one you can defend because you already tried to kill it.

---

## Template — copy per candidate

```
CANDIDATE #_
Primary contribution:  instrument / finding   (pick one)

SLOT 1 (task | unit):
SLOT 2 (input→output | exposure):
SLOT 3 (ground truth | comparison):
SLOT 4 (baseline | outcome)        ← FILL THIS ONE FIRST if outcome/metric:
SLOT 5 (metric+claim | moderator):

RESULT SENTENCE WITH BLANK:

TEST 1 answerable      pass / fail — why:
TEST 2 symmetric       pass / fail — why:
TEST 3 feasible        pass / fail — data? budget? calendar? LABELS?
TEST 4 increment       pass / fail — what's new afterward:
TEST 5 solo-scoped     pass / fail — why:

Most likely way this gives a confident but WRONG answer:
Which slot could I not defend out loud right now:
```

That last line is the one to be honest about. It is the whole point of the exercise.

---

## Related

- `docs/reading-list.md` — what to read before filling these in, and how to read it
- `docs/decisions-log.md` — where the choice of primary contribution gets logged once made
