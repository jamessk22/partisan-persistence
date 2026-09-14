# Criteria for a research question

Written 2026-07-28 during the project reassessment. Hold every candidate question against this
before committing to one. A question that fails a Part 2 test is unbuildable; a question that
fails Part 3 is buildable and not worth building.

Answer in writing. A criterion you can only answer in your head is one you haven't answered.

---

## Part 1 — The anatomy: five slots, all must be fillable

**Fill slot 4 first.** Always. It is the guardrail against the failure that cost this project a
month: writing a question about *belief* and building an instrument that measures *behavior*.

| # | Slot | The question it answers |
|---|---|---|
| 1 | **Unit** | What is one row in your data? A post? A claim? A claim-community pair? A user-week? |
| 2 | **Exposure** | What varies across units — and does it vary for reasons unrelated to the outcome? |
| 3 | **Comparison** | Compared to what? Name the counterfactual explicitly. |
| 4 | **Outcome** | What number moves, measured how, over what window? **Write this first.** |
| 5 | **Moderator** | Does the effect differ by something? This is where "differently across communities" lives. |

Choosing the unit determines the whole project. Reddit-you and X-you had different units and it
was never said out loud — that silence is how the question drifted.

---

## Part 2 — Can you answer it?

### 2.1 Answerable

Write the finding as a sentence with blanks:

> "A published correction changed ______ by ______ relative to ______."

If you can't produce the blanks, you have a topic, not a question.

### 2.2 Outcome-first honesty

Having written slot 4 as a number you can literally observe, read the question back. **Do you
still care about it?**

Your motivation is about *belief* — people refusing to update. Nearly everything obtainable from
platforms is *behavior* — spread, engagement, reposts. The literature splits the same way:
belief work is experiments and surveys, observational platform work is behavior. If your question
crosses that line without you noticing, you will build the wrong instrument. Crossing it
*deliberately* is fine. Drifting across it is not.

### 2.3 Feasible

- Does the data exist, and can you actually get it?
- Is it legally and ethically clean — platform terms, no prohibited research use? **If this is a
  judgment call, log the judgment and the reasoning, don't just make it.**
- Does it fit ~$100 and your calendar?
- Is n large enough, and is the variation you need actually present in it?

### 2.4 Construct validity — is your measure the thing you named?

The trap that has caught this project twice:

- An **inferred cluster** is not a **community**. A subreddit has members, moderators, norms, and a name participants recognize. A graph partition is a statistical artifact.
- **Appreciation of a fact-check** (upvotes on the correction) is not **continued circulation of the claim**.
- **Engagement suppression** is not **persuasion**. A note can crush reach via downranking while changing nobody's mind.

For each construct in your question, write the sentence: *"I claim to be measuring X. I am
actually observing Y. The gap between them is Z, and here is why Z is acceptable."* If you can't
finish that sentence, the question isn't ready.

### 2.5 Validatable — is there ground truth?

Every instrument you build needs a hand-labeled evaluation set and a precision bar. So: **can a
human look at one row and say whether the instrument got it right?**

- Claim matching: yes. A person can judge whether a post asserts a given claim.
- Community membership on a platform without communities: no. There is no fact of the matter.

An instrument you cannot validate cannot appear in a project whose contribution is auditability.

### 2.6 Scope discipline

**One new instrument, not two.** Every additional instrument needs its own validation set, its
own precision gate, and its own defense. If a candidate question requires building two things
that don't exist yet, it is not a question, it is two projects.

---

## Part 3 — Is it worth answering?

### 3.1 The increment

Not "has anyone touched this," but: **what does the world know after your paper that it didn't
before, and is that increment worth a year?**

Replication passes this test *if* your evidence is credible enough to move someone's confidence.
Extension usually passes it more cheaply.

### 3.2 Credibility parity

If you are checking or extending an existing finding, ask honestly: **is your evidence at least
as strong as theirs?**

If they had full-archive platform data and you have n≈550 with no pre-period, then agreement
credits them and disagreement gets blamed on your method. Your result is absorbed either way.
That's not a reason to avoid extension — it's a reason to pick a question whose answer their
data structurally *couldn't* produce, so you aren't competing with their estimate at all.

### 3.3 Symmetry

**Is the null as publishable as the effect?** You pass this one instinctively — keep it. Write
down both results in advance and confirm you'd publish either.

### 3.4 So what

Who changes their mind, or changes what they do, because of your answer? Name an actual person or
role — a platform designer, a fact-checking organization, a researcher who'd build on it.

Worth knowing for framing: **platforms have been retreating from fact-checking commitments since
early 2025.** You'd be studying an intervention that is being withdrawn. That cuts both ways —
it raises the stakes and it means your audience may be arguing about whether to keep something
rather than whether to build it.

---

## How to use this

For each candidate question, produce a filled table (Part 1) and a written yes/no with reasoning
for each of 2.1–2.6 and 3.1–3.4. Roughly a page per candidate.

Then kill the ones that fail. Expect most to fail — that's the point. Three honest candidates
where two die is a good outcome; the survivor is one you can defend because you already tried to
kill it.

**A question that arrives already passing every test should be treated as suspicious.** It
probably means the tests were applied loosely, or the question came from somewhere other than
your own reasoning.
