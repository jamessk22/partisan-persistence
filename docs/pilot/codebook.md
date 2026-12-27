# Codebook

The rules for labeling a snope–target pair, in my own words. Source: Parekh, Margolin & Ruths
(2020), DOI 10.1145/3394231.3397904. Terms are defined in the word list in `../START-HERE.md`.

<!-- Every blank is marked TODO. Give a page number for anything taken from the paper. If the paper
     doesn't say, write "not stated" instead of guessing: stop condition 1 needs to know which. -->

---

## 0. Definitions from paper (146)
| Term | Definition|
| --- | --- |
| Submission | Main user post within community discussion thread (top level). Contains title (URL/question/claim) and text body |
| Comment | Children node to submissions. Only contains text body |
| Post | Both Submissions and Comments; found the combination to have no affect |
| Snope | Post that contains fact-checking URL |
| Target      | Parent of snope                                      |
---

## 1. What counts as a snope

**Definition:** A post that contains a fact-checking URL, and that isn't at the submission level

<!-- Where "My rule" differs from Parekh's, that row is one of the named differences stop
     condition 1 asks for. The link matcher (Block 3) follows the "My rule" column. -->

| Question | Parekh's rule (146) | My rule |
|---|---|---|
| Which sites count? | Snopes.com & Politifact.com  | Same for the Pilot; + .gov websites for the later analysis |
| Which months? | "Sept-Dec, 2016"  | Same (inclusive) |
| What does the snope count (e.g. 8,084) add up: comments, links, or snope–target pairs? | Posts containing fact-check links; parent/child snoping pair collected  | Same |
| Do posts that link to a fact-check count, or only comments? | Only replies: a snope replies to a submission or to a comment anywhere in the thread. Replies to the snope are not collected | Same |
| Does a link inside quoted text (`> ...`) count? | Not stated | Yes |
| One comment with two or more fact-check links? | Not stated | Yes: sort if both point at same argument, unspecified if not |
| The same comment or link posted repeatedly? | Not stated | Yes |
| Comments by bots? | Not stated | No |

## 2. What counts as its target

**Definition:** The post that the snope is replying to, regardless of its status

| Question | Parekh's rule (146) | My rule |
|---|---|---|
| Always the direct parent, or can it be something else? | Always direct parent | Same |
| Target is a post with text: title, body, or both? | Any post with a snope reply | Same |
| Target is a post that is only a link? | Not stated | Title plus URL (Pilot plan, Block 4) |
| Target is deleted or removed? | Treat as missing **NB:** moderator bots on The_Donald frequently remove main posts that point to Politifact.com | Same for pilot, possible deviation for later analysis |
| Target was written by the same person as the snope? | Not stated | Keep |

---

## 3. Which category wins

<!-- One yes/no question per category, in the order they are checked. Stop at the first yes.
     If the paper's order isn't a straight list, change this section to match the paper. -->

1. Was the target deleted by an administrator? → **Deleted-Admin**
2. Was the target deleted by the user? → **Deleted-User**
3. Is the snope unrelated to the target? → **Off-target**
4. Did the target request more information about a claim, which was addressed by the snope? → **Target-Induced**
5. Does the snope refute a claim by the target? → **Correction**
6. Does the snope relate to the target? → **Unspecified**

**When I can't decide between two:** Unspecified, or Deleted-Admin

**What I may look at while labeling** (only the pair, the rest of the thread, the linked article): Only the pair, as they did in the study (part of the reason for such an vast *Unspecified* category), and the fact-check URL

---

## 4. The six categories

<!-- Same order as section 3, so the number is also the key you press in the labeling script.

     Definition: the zero-shot prompt (Block 6) is built from these plus section 3, so each has to
     make sense to someone who has read nothing else in this file.

     Example: from the paper or made up. Don't copy one from the corpus: its text is never
     released, and the pair could turn up in your sample. -->

### 1. Deleted-Admin

- **Definition:** The target was deleted by the administrator
- **Choose it when:** ^
- **Page:** 147

### 2. Deleted-User

- **Definition:** The target was deleted by the user
- **Choose it when:** ^
- **Page:** 147

### 3. Off-target

- **Definition:** The snope is non sequitur to the target
- **Choose it when:** ^
- **Page:** 147

### 4. Target-Induced

- **Definition:** The target requested specific information or evidence regarding a claim, which was provided by the snope, with a link
- **Choose it when:** "Target (a) explicitly asked for a source or reference, (b) asked for proof of a claim made earlier (potentially by the snoper), or (c) emphasizes lack of evidence or proof in a previous comment (potentially made by snoper). Target's motivation behind soliciting facts appears to be: (i) target is searching for truth, shows curiosity for facts, and (ii) target wants to win an argument and challenges their opponent for evidence or proof"
- **Don't choose it when** (and what to choose instead): The snope doesn't clearly relate to or reply to the target: **Unspecified**
- **Example:** Target Post: "Surely you've got a source to back up this claim that immigration restrictions are unconstitutional. I'll wait." Snope Post: "https://politifact.com/georgia/article%20/2015/dec/11/donald-trump-proposes-%20banning-muslims-coming-us-di/ [URL no longer live] If you want proof that it's unconstitutional, look at the first amendment."
- **Page:** 147

### 5. Correction

- **Definition:** The snope refutes a claim in the target
- **Choose it when:** The snope's website refutes the target's claim, either by explicitely saying it is false, or pointing out nuances in the argument. May include cases of only a link in reply, if it is clearly a rebuttal.
- **Don't choose it when** (and what to choose instead): The snope refutes a claim, but not the one by the target; **Unspecified**
- **Example:** *Target Post*: "Why do the Kahns look so doom and gloom all the time? Is it because of the guilt of using their son as a weapon against Trump for a cool $375,000?" *Snope Post*: "Wrong. http://www.snopes.com/khizr-khan-375000-clinton-foundation/"
- **Page:** 147

### 6. Unspecified

* Definition: Default category; "The snope uses the URL to provide factual evidence or information as a part of an argument or ongoing discussion, however, no such information was requested, and the URL does not correct or dispute information in the target."
* Choose it when: It is difficult to discern between the prior two categories.
* Don't choose it when (and what to choose instead):
* Example: "(a) snoper cites the fact-checling websites to support their argument, (b) snoper agrees with the target's claim and share more facts (although the target did not ask for them, as in Target-induced), (c) snoper researches facts and shares link to fact-checking websites."
* Page: 147

---

## 5. Facts to record from the paper

**Snope counts.** They total 9,353.

| Count | Community |
|---|---|
| 8,084 | r/politics |
| 1,044 | r/The_Donald |
| 225 | r/hillaryclinton |

**How the 100 double-coded items were chosen** (κ = 0.62 comes from these): Random Sample (method not stated) from r/politics

**The merge from seven categories to six:** which were merged, and why: **Supporting arguments**: snoper presents unique argument without refuting original claim; **Sharing facts**: "Snoper uses fact-checking websites to share factual information. This includes instances where (a) snoper may agree with target's claim and shares more facts, (b) snoper researches facts online and shares them, (c) snoper does not say anything except posting a link to a fact-checking website."  Merged due to it being difficult to distinguish the two, which led to low inter-rater agreement. Merged into *Unspecified*

## 6. Is the link about the post, or does it support the post?

<!-- For decision E. "About the post": the fact-check covers the claim the target makes.
     "Supports the post": its verdict agrees with the target. -->

- **Do the six categories separate these two?** No, reason for the *Unspecified* category
- **Which categories tell me the link is about the post, and which leave it unclear?** Clear: *Target-induced* & *Correction*. Unclear: *Unspecified*. Unrelated: *Off-target*, *Deleted-Admin*, & *Deleted-User*
- **Does labeling need an extra question for this?** No, keep as *Unspecified*
