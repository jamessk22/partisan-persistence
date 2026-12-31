# Decisions log

**This log outranks every other document in the repo**, including `CLAUDE.md`, `START-HERE.md`,
and the specs. A later entry overrides an earlier one. Past entries are never rewritten; a changed
mind gets a new entry that names the one it supersedes.

Entry format: `## YYYY-MM-DD — Title`, then **Decision:** / **Alternatives considered:** /
**Consequences:**. First person where the entry is about James. A choice not yet made is logged
`PENDING — NOT DECIDED`.

## Index

| Date | Status | Entry |
|---|---|---|
| 2026-07-26 | note | [Package version notes](#2026-07-26---package-version-notes) *(informal, predates the format; PRAW has since been removed)* |
| 2026-07-26 | DECIDED | [Reddit Data API is closed to this project](#2026-07-26--reddit-data-api-is-closed-to-this-project) *(its rejection of third-party archives is superseded — see 2026-09-27)* |
| 2026-07-26 | DECIDED | [Replacement-platform survey: Bluesky, Mastodon, and YouTube rejected](#2026-07-26--replacement-platform-survey-bluesky-mastodon-and-youtube-rejected) |
| 2026-07-26 | SUPERSEDED | [Telegram as replacement venue; intervention-source reordering](#2026-07-26--superseded-telegram-as-replacement-venue-intervention-source-reordering) |
| 2026-07-26 | SUPERSEDED as the plan; named fallback | [X-primary claim-linked design adopted; Telegram deferred](#2026-07-26--decided-x-primary-claim-linked-design-adopted-telegram-deferred) *(see 2026-09-27)* |
| 2026-09-14 | RESOLVED 2026-09-27 | [X-primary design left; Reddit snope-function direction proposed](#2026-09-14--pending-x-primary-design-left-reddit-snope-function-direction-proposed-not-decided) |
| 2026-09-25 | RESOLVED 2026-09-27 | [Public Reddit archives: reopening the 2026-07-26 rejection](#2026-09-25--pending-public-reddit-archives--reopening-the-2026-07-26-rejection) |
| 2026-09-25 | DECIDED | [Documentation audit: corrections to the ledger and supporting docs](#2026-09-25--documentation-audit-corrections-to-the-ledger-and-supporting-docs) |
| 2026-09-27 | DECIDED | [Arctic Shift public archives approved; supersedes the 2026-07-26 rejection](#2026-09-27--decided-arctic-shift-public-archives-approved-supersedes-the-2026-07-26-rejection) |
| 2026-09-27 | DECIDED | [Snope-function direction adopted with R1 kill criteria; X-primary becomes the named fallback](#2026-09-27--decided-snope-function-direction-adopted-with-r1-kill-criteria-x-primary-becomes-the-named-fallback) *(kill criterion 3's 0.62 threshold superseded 2026-11-26; criteria 1 and 3 reworded 2026-12-18; criterion 1a met 2026-12-29 and the direction continued)* |
| 2026-09-27 | DECIDED | [The primary contribution is the instrument, not a finding](#2026-09-27--decided-the-primary-contribution-is-the-instrument-not-a-finding) |
| 2026-09-27 | RESOLVED 2026-09-29 | [Usernames in raw Arctic Shift files — hard rule 4 against hard rule 7](#2026-09-27--pending-usernames-in-raw-arctic-shift-files--hard-rule-4-against-hard-rule-7) *(option 2, extended: only cleaned data is kept)* |
| 2026-09-28 | PENDING | [Hard rule 1 (validation gate) rewritten for classification: κ gate plus a Correction-class floor](#2026-09-28--pending-hard-rule-1-validation-gate-rewritten-for-classification) *(κ threshold now set against my own measured agreement, 2026-11-26; numbers still blank)* |
| 2026-09-29 | DECIDED | [R1 collection moves to an API script; all four months re-fetched after the browser tool was found to drop records](#2026-09-29--decided-r1-collection-moves-to-an-api-script-all-four-months-re-fetched-after-the-browser-tool-was-found-to-drop-records) |
| 2026-09-29 | DECIDED | [Author identifiers pseudonymized: HMAC-SHA256 truncated to 16 hex characters](#2026-09-29--decided-author-identifiers-pseudonymized-hmac-sha256-truncated-to-16-hex-characters) |
| 2026-09-29 | DECIDED | [Only a cleaned Parquet corpus is stored; raw pulls are temporary; resolves the 2026-09-27 username PENDING](#2026-09-29--decided-only-a-cleaned-parquet-corpus-is-stored-raw-pulls-are-temporary-resolves-the-2026-09-27-username-pending) *(amended 2026-11-26: an author-hashed raw archive is kept for Sep–Dec 2016)* |
| 2026-09-29 | RESOLVED 2026-11-26 | [Usernames inside comment bodies: hard rule 4 cannot be met as written](#2026-09-29--pending-usernames-inside-comment-bodies-hard-rule-4-cannot-be-met-as-written) *(text left as written, never released)* |
| 2026-11-09 | DECIDED | [Claude builds the data pipelines; I write the code the paper has to justify](#2026-11-09--decided-claude-builds-the-data-pipelines-i-write-the-code-the-paper-has-to-justify) |
| 2026-11-09 | PENDING | [The demonstration and the data scope: test the fact-check-link shortcut against Bond & Garrett (2023)](#2026-11-09--pending-the-demonstration-and-the-data-scope-test-the-fact-check-link-shortcut-against-bond--garrett-2023) |
| 2026-11-26 | DECIDED | [Usernames inside comment text are left as written; resolves the 2026-09-29 PENDING](#2026-11-26--decided-usernames-inside-comment-text-are-left-as-written-resolves-the-2026-09-29-pending) |
| 2026-11-26 | DECIDED | [Keep a compressed raw archive of the Sep–Dec 2016 pull, with `author` hashed; amends the 2026-09-29 cleaned-only entry](#2026-11-26--decided-keep-a-compressed-raw-archive-of-the-sepdec-2016-pull-with-author-hashed-amends-the-2026-09-29-cleaned-only-entry) |
| 2026-11-26 | DECIDED | [Author flair is kept in the cleaned corpus; corrects the evidence in the 2026-09-29 cleaned-only entry](#2026-11-26--decided-author-flair-is-kept-in-the-cleaned-corpus-corrects-the-evidence-in-the-2026-09-29-cleaned-only-entry) |
| 2026-11-26 | DECIDED | [The collection script passes the match test and is cleared for real runs](#2026-11-26--decided-the-collection-script-passes-the-match-test-and-is-cleared-for-real-runs) |
| 2026-11-26 | DECIDED | [κ = 0.62 is a reference point, not the ceiling; the ceiling is the agreement I measure with a second labeler](#2026-11-26--decided-κ--062-is-a-reference-point-not-the-ceiling-the-ceiling-is-the-agreement-i-measure-with-a-second-labeler) |
| 2026-11-28 | DECIDED | [The corpus is what Arctic Shift served at collection; 78 comments removed from the source since the browser download are not restored](#2026-11-28--decided-the-corpus-is-what-arctic-shift-served-at-collection-78-comments-removed-from-the-source-since-the-browser-download-are-not-restored) |
| 2026-12-18 | DECIDED | [The Pilot runs on the Arctic Shift corpus, not the browser-tool files (decision C)](#2026-12-18--decided-the-pilot-runs-on-the-arctic-shift-corpus-not-the-browser-tool-files-decision-c) |
| 2026-12-18 | DECIDED | [Kill criteria 1 and 3 reworded (decision D); amends the 2026-09-27 direction entry](#2026-12-18--decided-kill-criteria-1-and-3-reworded-decision-d-amends-the-2026-09-27-direction-entry) *(criterion 3 amended 2026-12-31: all 100 pairs are relabeled, not 30)* |
| 2026-12-26 | DECIDED | [The Pilot counts only Snopes and PolitiFact links; .gov links join in the later analysis](#2026-12-26--decided-the-pilot-counts-only-snopes-and-politifact-links-gov-links-join-in-the-later-analysis) |
| 2026-12-28 | DECIDED | [What counts as a link to a fact-checking site](#2026-12-28--decided-what-counts-as-a-link-to-a-fact-checking-site) *(a rough check on 2026-12-29 found that this rule being loose accounts for at most 189 of the gap with Parekh's count)* |
| 2026-12-29 | DECIDED | [Kill criterion 1a is met; the direction continues, and comparisons with Parekh's counts carry a caveat](#2026-12-29--decided-kill-criterion-1a-is-met-the-direction-continues-and-comparisons-with-parekhs-counts-carry-a-caveat) |
| 2026-12-30 | DECIDED | [Repeated comments are all kept when the Pilot pairs are sampled (decision J)](#2026-12-30--decided-repeated-comments-are-all-kept-when-the-pilot-pairs-are-sampled-decision-j) |
| 2026-12-31 | DECIDED | [Kill criterion 3 uses a relabel of all 100 Pilot pairs, not 30; amends the 2026-12-18 entry](#2026-12-31--decided-kill-criterion-3-uses-a-relabel-of-all-100-pilot-pairs-not-30-amends-the-2026-12-18-entry) |

## Paths in older entries

Entries written before the 2026-09-14 reorganization cite paths that have since moved. The entry
text is left as written; use this map.

| Cited as | Now at |
|---|---|
| `docs/community-notes-audit/…` | `docs/archive/community-notes-audit/…` |
| `question-criteria.md` | `docs/archive/question-criteria-superseded.md` |
| "the spec", spec § N, `partisan-persistence-project-spec-v2.md` | `docs/archive/spec-v2-x-leg.md` |
| `partisan-persistence-project-spec.md` (v1) | `docs/archive/spec-v1-pre-reddit-closure.md` |
| `implementation-plans/`, "Week 1 Blocks" | `docs/archive/plans/` |

---

## 2026-07-26 - Package version notes
- Python version: 3.12.5
- Praw version 8.0.2

## 2026-07-26 — Reddit Data API is closed to this project

**Decision:** Stop pursuing Reddit Data API access. Reddit is removed as a viable data
source for this project under its current policies. No further time is spent on app
registration, and PRAW is removed from the Week 1 critical path.

**Evidence.** Attempted to register a script-type app at `old.reddit.com/prefs/apps`
(name `partisan-persistence`, redirect URI `http://localhost:8080`). The form rejected
the submission and returned a pointer to the Responsible Builder Policy. Verified by
reload that no app was created. Three policy documents, read the same day, explain why:

- *Responsible Builder Policy* (updated 2026-06-05): access to Reddit data requires
  explicit prior approval; the Researchers section states that research using Reddit
  data collected outside the Reddit for Researchers (RFR) program violates the policy.
  <https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy>
- *Developer Platform & Accessing Reddit Data* (updated 2026-05-28), under "Can I
  perform research using Reddit developer tools and services?": answers No, names RFR
  as the only authorized avenue, and states that using developer tools or APIs for
  academic research is a policy violation.
  <https://support.reddithelp.com/hc/en-us/articles/14945211791892-Developer-Platform-Accessing-Reddit-Data>
- *Reddit for Researchers Program* (updated 2026-06-02): eligibility requires accredited
  university affiliation, application from an institutional email address, an IRB or
  equivalent ethics letter, and an institutional sponsor.
  <https://support.reddithelp.com/hc/en-us/articles/49381918834964-Reddit-for-Researchers-Program>

**Alternatives considered:**

- *Devvit (Reddit Developer Platform) as a collection vehicle* — rejected. The
  Developer Platform FAQ names developer tools explicitly in its refusal of research
  use. Independently, Devvit apps run inside subreddits and are installed by that
  subreddit's moderators, so collection from communities I do not moderate is not
  mechanically possible.
- *Apply to RFR* — rejected as infeasible and, separately, as insufficient.
  *Infeasible:* I have no accredited-institution affiliation or institutional email
  address. The RFR FAQ further states that any individual requiring access to source
  data must apply individually with their own institutional email, so even an approved
  faculty sponsor could not supply me with data.
  *Insufficient:* RFR delivers data through BigQuery Analytics Hub on a six-month
  delay, excludes deleted and removed posts, mandates deletion at project end, and
  prohibits redistribution. This is incompatible with three commitments already made
  here — the trailing-12-month study window, Decision C (retain `[removed]` content
  because dropping moderator-removed posts biases counts in the direction under study),
  and the open-artifact deliverable in spec § 11.
- *Third-party Reddit archives (e.g. Pushshift-derived datasets)* — rejected. Reddit's
  policy language covers unauthorized third-party tools. A project whose central claim
  is auditability cannot rest on a source its own documentation would have to describe
  as policy-violating.

**Consequences:** Spec hard rule 3 ("Reddit official API only") is void as written — it
was drafted for a world in which that access existed. Week 1 Blocks 2, 4, and 5 are
invalidated in their current form. The community-comparative leg of the project has no
data source until a replacement platform is chosen. The Reddit-specific schema
decisions from Block 1.1 (A–D) survive as design reasoning but their column-level
specifics are now platform-dependent and provisional.

**Note for the paper.** This closure is itself a documentable finding. Spec § 11
deliverable 3 requires stating which platform terms I operated under; the answer is now
that Reddit's terms made the study impossible for me, and would make it impossible for
any unaffiliated researcher. That is a substantive point about who is permitted to
study these platforms at all.

## 2026-07-26 — Replacement-platform survey: Bluesky, Mastodon, and YouTube rejected

**Decision:** Bluesky, Mastodon, and YouTube are each rejected as the replacement venue
for the community-comparative leg. Telegram is retained as the leading candidate but is
**not yet adopted** — see the pending-decision entry below.

**Selection criteria.** A replacement must satisfy three properties simultaneously,
because the research question requires all three: (1) ideologically opposed communities
of comparable substance, (2) enough circulating misinformation for the dependent
variable to be non-degenerate, and (3) open, legitimate access permitting corpus
retention. Reddit satisfied all three, which is why it was chosen originally.

**Alternatives considered:**

- *Bluesky* — rejected on criteria 1 and 2, despite excellent access. The firehose and
  Jetstream are free, unauthenticated, and support 72-hour replay. But a PLOS One
  network study reports a lopsided user base — 60%+ of shared links to left-aligned
  domains, ~20% centrist, ~8% right-leaning, 0.16% classified extreme right — leaving
  no opposed community to compare against. The same literature reports ~0.14% of posts
  containing questionable, propaganda, or fake-news domains, which would leave the
  dependent variable near zero.
  <https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0318034>
- *Mastodon* — rejected on criterion 3. The API is free and spans 8,500+ instances, but
  a 2025 study of fediverse data ethics found that many instance privacy policies
  explicitly prohibit data collection for research, and that most surveyed studies
  collected anyway. Honoring those policies means per-instance consent negotiation;
  ignoring them is not available to this project. Political volume is also low and
  fragmented across servers. <https://arxiv.org/abs/2505.07606>
- *YouTube* — rejected on criterion 3, despite satisfying 1 and 2 well. The Data API is
  official and free, the channel ecosystem is genuinely ideologically balanced, and
  comment threads reproduce the reply-tree structure Reddit offered. But the API
  Services developer policies require stored comment text to be deleted or refreshed
  every 30 days. A longitudinal before/after corpus cannot be held under that rule. The
  YouTube Research program lifts the restriction and is gated on academic affiliation
  in the same way RFR is.
  <https://developers.google.com/youtube/terms/developer-policies>

**Consequences:** Of the platforms surveyed, only Telegram satisfies all three criteria
at once. The survey also establishes a pattern worth stating in the paper: post-2023
platform governance has made open misinformation research conditional on institutional
affiliation, and the platforms that remain open are open partly because they are less
studied.

## 2026-07-26 — SUPERSEDED: Telegram as replacement venue; intervention-source reordering

> **SUPERSEDED same day** by the X-primary decision below. Telegram was considered as the
> *replacement* venue for Reddit; it is instead **deferred as a possible second venue**,
> decided at a milestone rather than a date. The reasoning below — on ideological
> asymmetry, the unit of circulation, and cross-platform identification — remains the
> substance of what that later decision has to answer, which is why it is kept in full.

**Status when written: NOT DECIDED.** Recorded so the reasoning is not lost and so the
eventual decision is dated honestly rather than backfilled.

**Leading option.** Telegram public channels as the circulation venue. DFRLab
constructed a 5,955-channel dataset via Telegram's official API and found strong
ideological homophily, with distinct clusters framing identical topics differently —
close to this project's actual research question.
<https://dfrlab.org/2022/03/23/understanding-telegrams-ecosystem-of-far-right-channels-in-the-us/>

**Open problems that must be resolved before adoption:**

1. *Ideological asymmetry.* The US left-wing Telegram ecosystem is thin relative to the
   right-wing one, which risks reproducing the imbalance problem in new form. Candidate
   responses: accept and statistically control; match channels on activity volume rather
   than seeking equal counts; reframe the comparison axis (homogeneous vs. heterogeneous,
   mainstream vs. fringe); or adopt a country-comparative framing, since non-US Telegram
   ecosystems are more balanced (<https://arxiv.org/html/2504.19594v1>) at the cost of
   language and domain expertise.
2. *Unit of circulation.* Telegram channels are broadcast-plus-comments, not threaded
   discussion. Circulation must be redefined in terms of forwards and channel-to-channel
   propagation. The claim-matching pipeline is unaffected; the outcome metrics in
   spec § 7.1 are not.
3. *Cross-platform causal identification.* With circulation on Telegram and fact-checks
   published elsewhere, the intervention and the venue are no longer the same platform.
   Any effect estimate must argue that the fact-check plausibly reached the venue.

**Provisional consequence — intervention-source reordering.** If Telegram is adopted,
ClaimReview becomes the *primary* intervention source and X Community Notes is demoted
to a robustness check. Reasoning: a ClaimReview-indexed rating from a fact-checking
organization is a platform-agnostic public event with a date, and can plausibly
propagate anywhere; a Community Note is an artifact attached to a specific tweet, whose
causal reach into a Telegram channel is weak and hard to defend. The spec treats these
two sources as roughly interchangeable. They are not, once the venue changes. Hard rule
6 (fact-check dates are critical) is unaffected and arguably strengthened, since
ClaimReview carries explicit review dates.

**Anticipated method for community ideology labeling** (to be logged properly if
adopted): domain-based ideology scoring — score each channel by the media domains it
shares, against a published external media-bias dataset — supplemented by
forward-network community detection and a hand-coded seed set with written criteria.
This suits the project's framing rule: the ideological judgment lives in a citable
external source a reviewer can inspect and dispute, rather than in my own judgment.
Claimed as auditable, not as neutral.

## 2026-07-26 — DECIDED: X-primary claim-linked design adopted; Telegram deferred

**Status: ACCEPTED.** This entry was first written as PENDING — NOT DECIDED earlier the
same working session, then amended once when the Community Notes audit disproved its
original pre/post design, then accepted. That sequence is left visible on purpose: the
design was adopted *after* measurement contradicted its first form, not before.

**Decision:** The X-primary, claim-linked design below is the plan of record for the
project. Reddit is closed; X Community Notes is the trigger source; the X API is used for
targeted lookups only; the comparison is treated versus control.

**Telegram is explicitly NOT part of this decision.** It is deferred as a possible second
venue, to be decided separately. Until that entry is written, Telegram is not scope, and no
work is scheduled against it.

**The trigger is a milestone, not a date.** Deliberately so: a calendar window set now would
be a guess made before any of the work exists, and the inputs to this decision are
things I cannot know yet — what the pipeline actually looks like, what unforeseen changes it
has needed, and how much time is genuinely left.

> **Trigger — assess when the X-leg analysis is finishing, and not before.** Concretely:
> effect estimation, valence moderation, and resurfacing analysis are done; robustness
> checks have run against the frozen config; and no further data-science work on the X leg
> is planned. That is the moment the question becomes answerable with evidence instead of
> optimism.
>
> **What to weigh at that point:**
>
> 1. How much time actually remains before the paper deadline, measured then, not projected now.
> 2. Whether a second hand-labeled evaluation set is affordable in that time — the matcher is
>    validated on X text, and Telegram text is a different distribution.
> 3. Whether the asymmetry, unit-of-circulation, and cross-platform identification problems
>    in the superseded Telegram entry above have workable answers by then.
> 4. What the project has actually become — including changes not yet foreseen, which there
>    will be.
>
> **Decision rule.** If the remaining time cannot absorb the ingestion adapter, a second
> evaluation set, collection, *and* analysis, the answer is no and Telegram becomes
> separately published follow-on work. Deciding "no" is a real outcome and a good one; the X
> leg is a complete paper alone.
>
> **Anti-drift clause.** Do not let this decision be made by default through silence. When
> the trigger condition is met, write the entry — go or no-go — the same week. A deferral
> that is never resolved is worse than either answer, because it leaves scope permanently
> ambiguous.

Revises the earlier Telegram entry by demoting Telegram from *replacement venue* to
*deferred second perspective*.

> **AMENDED same working session** (local date 2026-07-26; the audit run is stamped
> 2026-07-27 UTC, which is why later-dated timestamps appear in an entry headed 07-26).
> The original version of this entry
> specified a pre/post panel design on noted posts. Measured results from the Community
> Notes audit (`docs/community-notes-audit/community-notes-audit-results2.md`) showed that design is not
> executable — publication lag is far shorter than the data-release lag. The design
> section below is the corrected version; the superseded reasoning is preserved in the
> "Superseded: pre/post panel" subsection so the correction is legible rather than
> silent.

### The design

X becomes the primary data source. The X Community Notes public dataset is free and
identifies which posts carry a correction and when. Rather than paying to search X
broadly, I pay only to look up posts the free dataset has already flagged as relevant.

**Treatment and control, not before and after.** Only ~11% of notes ever reach
CURRENTLY_RATED_HELPFUL (322,178 of 2,915,814 measured). The other ~89% are notes
someone wrote about a post that never became publicly visible. That yields a natural
comparison:

- **Treated:** post carried a note that reached CRH and was publicly displayed.
- **Control:** post carried a note that was written but never published.

Both groups were flagged as misleading by a human rater. Only one received the public
correction. Comparing engagement trajectories across the two groups substitutes for the
within-post pre-period that is not observable, and is a stronger identification strategy
than the pre/post design it replaces.

Collection follows from this: poll posts whose notes are written but not yet published.
Most never publish and become controls; the minority that publish late become the
treated group with a genuine pre-window. Nothing collected is wasted.

### Superseded: pre/post panel on noted posts

The original formulation tracked each noted post's `public_metrics` on a schedule and
treated the note's visibility timestamp as an event partway along the engagement curve.
**Measured and rejected.** Median lag from note written to first CRH is **0.3 days**
(~7 hours); p75 is 0.7 days; only **7.6%** of published notes have a lag of 3+ days.
The Community Notes data release itself lags ~2 days. So by the time the free dataset
discloses a note, it has typically been publicly visible for over a day, and no
pre-treatment observation exists for roughly 92% of published notes. The share with a
usable lag has been stable since 2023 (8.2% in 2024, 7.2% in 2025, 7.6% in 2026), so
this is a structural property, not a transient regression.

The 7.6% slow-publishing subset remains usable as a narrow supplementary sample —
roughly 700/month at current volume, ~4,200 over six months of collection — but those
notes are the *contested* ones where raters struggled to converge. Any result restricted
to them carries a selection bias toward ambiguous claims and must say so.

The second venue is reached **through the claim, not in parallel**. Once a claim is
identified on X, I look for the same claim on Telegram and in ClaimReview. The claim is
the linking unit, so the same claim is observed under different structural conditions.
This is one project with one instrument, not two studies stapled together.

### Why the claim-linked form and not parallel studies

An earlier version of this idea ran two venue-specific studies and compared the results.
Rejected: comparing different claims across different venues confounds venue differences
with claim differences. Holding the claim constant removes that confound.

It also puts the instrument at the center. Recognizing that a Telegram forward and an X
post express the same claim *is* semantic claim matching — the pipeline is not
supporting infrastructure for this design, it is what makes the design possible. That is
the strongest available demonstration of the portable-auditable-instrument claim, and it
is the actual contribution.

### What this costs the original research question

The spec asks how fact-checking affects circulation differently *within* ideologically
opposed communities. X has no bounded communities, so on the X leg that dimension is
replaced by the political valence of the *claim* — left-coded vs. right-coded — scored
by the same external media-bias domain method proposed for Telegram. The bounded-
community version of the question survives only on the Telegram leg. The relevant
literature term for the underlying contrast is **platform affordances**; the question
becomes whether audience segregation conditions the effect of a correction.

### Access constraints that produced this design

- X pay-per-usage: \$0.005 per Post read, 2M reads/month cap, credits purchased upfront.
  <https://docs.x.com/x-api/getting-started/pricing>
- Pay-per-usage reaches **recent search only — a 7-day window**. Full-archive search is
  Enterprise-gated at a reported ~\$42,000/month. Basic and Pro, the former middle tiers
  carrying full-archive access, closed to new signups at the February 2026 cutover.
  No purchase between \$100 and Enterprise buys history.
- Consequence: a retrospective before/after design over a corpus is not available at any
  price I can pay. The panel-on-known-posts design is a direct response to that limit,
  not a preference.

**Two access questions still unverified** (cheap to settle with ~\$5 of credits):
whether `Counts: All` is genuinely callable on pay-per-usage — X's own price sheet lists
it at \$0.010/request while secondary sources say full-archive is Enterprise-only — and
whether Post lookup by ID returns posts older than 7 days, since lookup is not search.
Either answer materially changes the budget. Do not design around assumptions here.

### Cost model

Deduplication is per-24h-UTC, so each weekly re-fetch is a fresh charge. A post tracked
12 weeks costs ~\$0.06.

| Tracked posts/day | Window | Approx. 180-day cost |
| :--- | :--- | :--- |
| 100 | 12 weeks | ~\$1,080 — over budget |
| 20 | 8 weeks | ~\$144 — near budget |

Budget ceiling is ~\$100. The design is therefore **selectivity-constrained**: how I
choose which noted posts to track is a sampling decision with bias consequences, and it
gets its own log entry the day the criteria are set.

### Known problems, recorded now so they are not rediscovered later

1. **Non-commensurable measures.** X yields post-level engagement over time; Telegram
   yields forwards and channel-to-channel propagation. These are not one quantity.
   Comparisons are limited to *direction* of effect, never magnitude or ratio. Decided
   in advance specifically so it cannot be quietly relaxed later under reviewer pressure.
2. **Non-identical treatments.** A Community Note is in-platform and attached to the
   post; a ClaimReview fact-check is external. If a result fails to hold across venues,
   venue and treatment are confounded. Partial mitigation: run ClaimReview as a secondary
   intervention on the X leg to bridge the two.
3. **Selection bias from the intersection.** Claims present on both X and Telegram are
   plausibly the largest and most viral. Findings generalize to high-salience claims, not
   to misinformation generally. State as a limitation; do not overclaim.
4. **Thin intersection.** Claims noted on X ∩ present in the Telegram channel set ∩
   covered by ClaimReview may total only a few dozen. Plan for a descriptive or
   mixed-methods treatment rather than assuming inferential power.
5. **No propagation direction.** Without X archive access I cannot establish whether a
   claim reached X or Telegram first. Make no directional or causal-spread claims.
6. **Deleted posts.** Noted posts are deleted at high rates and lookup returns nothing.
   Record `deleted` distinctly from `fetch_failed` — deletion is an outcome, possibly the
   most interesting one, and collapsing the two would destroy that signal.
7. **Note written ≠ note visible.** A note is authored before it reaches Helpful status
   and becomes public. The intervention timestamp is the visibility one. Under hard rule
   6 this is the single most important field in the dataset; reading the wrong column
   would silently invalidate every result.
8. **Evaluation/analysis leakage.** Partition by *claim*, not only by date. If claims
   used to tune thresholds reappear in the analysis set, the hard-rule-1 precision figure
   is inflated on exactly the metric that gate exists to protect. Note also that the
   spec fine-tunes pre-trained models rather than training from scratch, so what is
   needed is a hand-labeled *evaluation* set, not training data.
9. **Treatment can be withdrawn — confirmed, with the mechanism now known.** 22.8% of CRH
   notes (73,531) leave published status. The corrected audit re-run shows this is almost
   entirely **reversion to NEEDS_MORE_RATINGS** — the note stops being displayed — and
   almost never a reversal of judgment: only 28 notes of 322,178 (0.009%) ever reach
   `CURRENTLY_RATED_NOT_HELPFUL`. Treatment is therefore an *interval* with a duration,
   not a flag, and duration is a usable dose variable rather than a nuisance. The 28
   genuine reversals are too rare to model; note and exclude them.

### Measured findings from the Community Notes audit

Full results: `docs/community-notes-audit/community-notes-audit-results2.md` (snapshot 2026-07-26, run
2026-07-27). Measured over 2,915,814 notes and 3,112,033 status-history rows.

**Confirms the design is viable on volume.** ~9,000–10,000 notes reach CRH per month
through 2026, trending up since mid-2025. 2,325,432 notes (~80%) carry the
`MISINFORMED_OR_POTENTIALLY_MISLEADING` classification, so the relevant population is
most of the dataset rather than a fringe of it.

**Confirms repeat-noting is real.** Among published notes, 9,784 exact-duplicate
clusters span more than one post, covering 37,367 posts; the largest single cluster
spans 107 distinct posts. This is a *lexical floor* — exact and near-duplicate matching
only, catching copy-paste and missing paraphrase — so the semantic rate is strictly
higher. The circulation proxy has a measured foundation rather than an assumed one.
Also relevant: 28.5% of noted posts carry more than one note.

**Media notes are a free validation set.** 160,817 notes (5.5%) are media notes, which
X applies to *every post containing the same image*. X has therefore already performed
and published the "these distinct posts carry the same content" grouping. This is
machine-labeled ground truth for the matcher's clustering stage, available at a scale
hand-labeling cannot reach. It does not replace the hand-labeled evaluation set required
by hard rule 1 — machine labels cannot validate a machine — but it can bootstrap
threshold-setting and sharply reduce how much hand-labeling is needed to reach the gate.

**Corrected re-run (`community-notes-audit-results2.md`, run 2026-07-27T03:44 UTC).** The
schema-drift fault was a wrong column name in the audit script: the field is
`mostRecentNonNMRStatus`, not `latestNonNMRStatus`. Fixed; the transition matrix now
populates. **All other measured figures are identical across the two runs**, so the volume,
lag, repeat-noting, and media-note findings above stand unchanged.

The populated matrix, restricted to notes that ever reached CRH:

| first → most recent (non-NMR) | CURRENTLY_RATED_HELPFUL | CURRENTLY_RATED_NOT_HELPFUL |
|---|---|---|
| CURRENTLY_RATED_HELPFUL | 322,150 | 28 |

**Reading it correctly matters, because it appears to contradict the Tier table and does
not.** `mostRecentNonNMRStatus` excludes NEEDS_MORE_RATINGS by construction, so a note that
goes CRH → NMR still shows CRH as its most recent non-NMR status. Tier 3's 73,531 notes are
therefore overwhelmingly notes that reverted to NMR — display withdrawn — rather than notes
reversed on the merits. The two figures measure different events.

**Status tiers, now trustworthy:**

- **Tier 1 — locked CRH, clean onset: 230,709 (71.6% of CRH).** Permanent, unambiguous
  treatment. **This is the primary-specification sample**, and at 230k it is not a
  constraint.
- Tier 2 — currently CRH but unlocked: 17,478 (5.4%).
- Tier 3 — left CRH: 73,531 (22.8%). Not contaminated data; a **dose-response robustness
  sample**, since display duration varies.
- Excluded retro-lock artifact (2023-01-20): 460.

**Correction to an earlier caution in this entry.** The first run's degenerate matrix was
taken as grounds to distrust the whole Tier breakdown. That was too broad — the tiers were
computed from a different column and were correct throughout. Only the matrix was affected.

**Outstanding data-quality caveat:**

- 210,708 notes (7.2%) still have no `NoteStatusHistory` row, and the re-run reports the
  identical count. This is therefore **not** a truncated-download artifact that a fresh pull
  fixes — it is either a real property of the published data or a join fault in the script.
  Understand it before it silently removes 7% of the population from any status-derived
  analysis.

### Sequencing

X first, Telegram second if at all, and never in parallel. Collection on X begins before
the pipeline exists. Every layer above ingestion is written platform-agnostically from day
one so a second venue would be an ingestion adapter rather than a rewrite — that
constraint holds whether or not Telegram ever happens, because it is also what makes the
instrument portable.

**The Telegram decision is triggered by a milestone — completion of the X-leg analysis —
not by a date.** See the trigger, criteria, decision rule, and anti-drift clause in the
decision entry above. It is a genuinely open question, not a formality. **The X leg is a
complete paper alone.** If Telegram never happens, nothing is lost except an extension.

**Collect before building.** Code can be written in February; data from August cannot be
collected in February. X changed its entire pricing model in February 2026, so continued
access is not a safe assumption, and every week of collection banked is retained
regardless of what X does next. This inverts the usual build-then-collect order
deliberately.

### Open implementation questions

**These no longer gate the design decision — it is made.** They are unresolved
implementation unknowns that shape budget and schedule, and each gets its own log entry
when answered.

- ~~Community Notes dataset schema and volume~~ — **DONE 2026-07-27.** Answered by the
  audit above. Volume and repeat-noting confirmed; the pre/post design was disproved and
  replaced.
- ~~Schema drift on the status column~~ — **DONE 2026-07-27.** Wrong column name in the
  audit script; corrected to `mostRecentNonNMRStatus`. Status tiers confirmed.
- **Still open:** the 210,708 notes (7.2%) with no `NoteStatusHistory` row. Identical
  across both runs, so not a download artifact. Determine whether this is a property of
  the published data or a join fault before relying on any status-derived figure.
- The two \$5 X API access tests: whether `Counts: All` is callable on pay-per-usage, and
  whether Post lookup by ID returns posts older than 7 days. Both materially change the
  budget; do not design around assumptions.
- Whether the validation gate applies once or per-platform. It should be per-platform,
  which means two hand-labeled sets — a material addition to the schedule, and criterion 2
  of the Telegram trigger above. Moot if Telegram is declined.
- Selection criteria for which unpublished-note posts enter the control pool. This is a
  sampling decision with bias consequences and gets its own entry the day it is set.
## 2026-09-14 — PENDING: X-primary design left; Reddit snope-function direction proposed, NOT DECIDED

> *Resolved 2026-09-27 by "Snope-function direction adopted with R1 kill criteria; X-primary becomes the named fallback". The text below is as written on 2026-09-14.*

**Status: PENDING — NOT DECIDED.** This entry exists because a change of direction happened in
practice over seven weeks without being logged, which hard rule 2 does not permit. It records the
state accurately and leaves the decision itself open. **It is a draft of the record, not of my
reasoning — the judgment paragraphs are mine to write or correct.**

### What happened, from the repository record

Work on the X-primary design stopped after 2026-07-27 (last commit `1e9024e`). Between 2026-07-28
and 2026-08-24 the output was five documents rather than code: `reading-list.md`,
`question-criteria.md` (now in `archive/`), `research-question-criteria.md`,
`prior-work/starred-opportunities-review.md`, and `direction.md`. None were committed, and no log
entry recorded that the X design had been set aside. The preceding entry is dated 2026-07-26.

The build state is unchanged from that date: `db/schema.sql`, `src/pp/db.py`, `src/pp/hashing.py`,
and both test files are 0-byte placeholders, and `research.db` has no tables. Under hard rule 8 the
cost of the gap is that no collection ran during it.

### The proposed direction

Written up in full in `docs/direction.md`, which marks itself PROPOSED. In short: build the
computational tooling that Parekh, Margolin & Ruths (2020) asked for in print, classifying the
*function* of a fact-check citation against their six-category typology and their reported human
agreement ceiling of Cohen's κ = 0.62, using public Reddit archives rather than the Data API.
Instrument-primary. A second part attempts to rebuild their residual "Unspecified" category
inductively.

**Decision:** NOT DECIDED. The X-primary design from 2026-07-26 is not withdrawn by this entry and
the direction above is not adopted by it. Both are held open pending the evidence named below.

**Alternatives considered:**

1. *Adopt the snope direction now.* Cleaner for the October 1 Winter Term proposal, and it matches
   where the August work actually went. Rejected for the moment because the go/no-go pilot has not
   run and three of its own listed prerequisites are unresolved.
2. *Return to the X-primary design.* It is audited, viable, and the spec is written. Set aside in
   August over a concern about contribution rather than feasibility, which is a real concern and
   not one this entry resolves.
3. *Hold both open pending R1.* Chosen, on the grounds that a five-hour pilot is cheap relative to
   committing a three-week Winter Term to either.

**Consequences:**

- The spec of record is formally stale. `spec-v2-x-leg.md` is in `archive/` and nothing has
  replaced it. `docs/START-HERE.md` carries the decided/open ledger until a spec v3 exists.
- No implementation plan is active. Both files in `docs/plans/` describe the X leg.
- The stack above ingestion is no longer settled. The spec's retrieval-and-NLI design was built for
  claim *matching*; the proposed direction needs text *classification*. Carrying the old stack
  forward unexamined would be exactly the drift `research-question-criteria.md` was written to
  prevent.
- One sub-decision is bundled here and also unlogged: `direction.md` states the primary
  contribution is instrument rather than finding. `research-question-criteria.md` says explicitly
  that this must be decided and logged rather than inherited. It gets its own entry when made.

**What settles this, and by when:**

- **R1, the five-hour de-risking pilot.** Rebuild roughly 100 target–snope pairs from Arctic Shift,
  label them against the published codebook, run a zero-shot model on the same items. It measures
  corpus reproducibility, my actual annotation rate, and the ceiling.
- **The Ruths / Margolin email**, still unsent, which branches the annotation load between roughly
  2 and 20 hours.
- **The archive-legitimacy question**, which needs its own entry either way and is open in both
  directions: four 2025–26 papers cite Arctic Shift with a standard citation form, and Reddit
  requested removal of the Pushshift archive from Academic Torrents in July 2026. Precedent is not
  permission.
- **PNAS Nexus 2(3): pgad018**, unread, load-bearing for any claim about scale.

Target date: **before 2026-10-01**, because the Winter Term independent proposal is due then and a
proposal should not name a direction the log does not support.

## 2026-09-25 — PENDING: Public Reddit archives — reopening the 2026-07-26 rejection

> *Resolved 2026-09-27 by "Arctic Shift public archives approved; supersedes the 2026-07-26 rejection". The text below is as written on 2026-09-25.*

**Status: PENDING — NOT DECIDED.** Written because the repo's current documents described this
question as never decided, when the log had in fact decided it: the 2026-07-26 entry "Reddit Data
API is closed to this project" rejected third-party archives outright. Reopening a logged decision
needs its own entry, and this is it.

**What the 2026-07-26 entry decided.** Under *Alternatives considered*, it rejected
"Third-party Reddit archives (e.g. Pushshift-derived datasets)" on the grounds that "Reddit's
policy language covers unauthorized third-party tools. A project whose central claim is
auditability cannot rest on a source its own documentation would have to describe as
policy-violating."

**Where I stand now.** I think that rejection was wrong, and I expect to end up using Arctic
Shift. That is a lean, not a decision.

> **To be written by James before this entry can be marked DECIDED:** why the 2026-07-26
> reasoning no longer holds. Specifically, whether Arctic Shift counts as an "unauthorized
> third-party tool" under the Responsible Builder Policy, and how the paper's auditability claim
> survives using it. That second sentence of the July reasoning is the one a reviewer will quote
> back.

**Decision:** NOT DECIDED. Until a DECIDED entry supersedes it, the 2026-07-26 rejection is the
standing record, and no collection from Pushshift-derived archives is scheduled against it.

**Alternatives considered:**

1. *Reverse the rejection.* Evidence for it: four 2025–26 papers cite Arctic Shift with a standard
   citation form, and Pushshift supported 100+ papers in its first four years
   (`reading-list.md`, "Reddit archive precedent"). The proposed direction in `direction.md`
   depends on it.
2. *Keep the rejection.* Evidence for it: Reddit requested removal of the Pushshift archive from
   Academic Torrents in July 2026, and the July reasoning about auditability has not been
   answered. Precedent is not permission.

**Consequences:**

- This is the blocking question for `direction.md` and for R1. Every Reddit-based candidate in
  `prior-work/starred-opportunities-review.md` depends on it.
- Hard rule 8 still points at downloading early. Downloading is not use, but the decision should
  be written before the pilot, not after.

## 2026-09-25 — Documentation audit: corrections to the ledger and supporting docs

**Decision:** A consistency audit of every document in the repo found the following errors, which
were corrected in place in the current (non-archived) documents. Archived documents were left
unedited; their stale paths are mapped in `docs/archive/README.md` and at the top of this log.

1. **The archive question was misstated as never decided.** `START-HERE.md`, `CLAUDE.md`, and
   `direction.md` called Pushshift-derived archives "open," but the 2026-07-26 entry rejected them.
   Corrected to say so; the reopening is the PENDING entry above.
2. **`direction.md` listed three items as "Decided (by James)"** — ML/DS over computational social
   science, Reddit via public archives, instrument-primary — none of which is logged, two of which
   the same file or `START-HERE.md` lists as open. Relabelled as stated preferences, not decisions.
3. **The X design's status was described three ways** ("left," "still the plan of record," "not
   withdrawn"). Aligned to the 2026-09-14 entry: set aside in practice, formally held open.
4. **`week-02-x-leg-foundation.md` still claimed to be the plan of record.** Sealed; both X-era
   plans moved to `docs/archive/plans/`.
5. **`START-HERE.md`'s "Decided" table cited the archived spec** for five rows, against its own
   rule that every decided line cites a log entry. Split into logged decisions and standing rules
   not yet logged.
6. **The author-hashing scheme (salted HMAC-SHA256) was never logged.** It exists only as the
   example entry inside the week-01 plan's instructions. Listed as a log gap, not backfilled here.
7. **A must-read dropped out of every tracker.** arXiv:2601.17601 ("Why They Link"), which the
   prior-work review says to read "before any of this is real," was missing from
   `reading-list.md`, `direction.md`, and `START-HERE.md`. Added to all three.
8. **The prior-work review stated that Reddit dumps were "already in hand."** No Reddit data has
   been collected. Correction note added.
9. **`reading-list.md`** was missing every source from the two 2026-08-17 prior-work scans; its
   Nyhan citation gave the wrong volume; and its Parekh entry still asked for an author list that
   `direction.md` already had. Fixed.
10. **X-era code leftovers.** `src/pp/config.py` required X and Google Fact Check credentials at
    import, and the audit script wrote to a folder that no longer exists. Fixed.

**Alternatives considered:** Rewriting the affected log entries and archived files in place.
Rejected: the log's value is that past entries stay as written, and the archive README promises
the same for superseded documents.

**Consequences:** `START-HERE.md` now carries a "Gaps in the log" list. Those gaps are real
unlogged choices and should each get an entry the day they are actually decided.

## 2026-09-27 — DECIDED: Arctic Shift public archives approved; supersedes the 2026-07-26 rejection

*Drafted by Claude from my answers in the 2026-09-27 session.*
***Review status: Reviewed and accepted by me***


**Decision:** I approve Arctic Shift, the public successor archive to Pushshift, as a data source
for this project. This supersedes the rejection of third-party Reddit archives in the 2026-07-26
entry "Reddit Data API is closed to this project," and closes the 2026-09-25 PENDING entry. The
rest of the 2026-07-26 entry stands: the Data API and Reddit for Researchers remain closed to me.

**Why the 2026-07-26 reasoning no longer holds.** The July rejection rested on two sentences.

1. *"Reddit's policy language covers unauthorized third-party tools."* The Responsible Builder
   Policy and the Developer Platform terms govern people who access Reddit through its API and
   developer tools. I do not. My one registration attempt on 2026-07-26 was rejected and no app
   was created, so I hold no developer agreement with Reddit, and this project sends no requests
   to Reddit's services. The source I collect from is Arctic Shift, which states its purpose as
   making Reddit data accessible to researchers, publishes no terms prohibiting research use, and
   runs a removal-request process. I accept that the policy's Researchers section says research on
   Reddit data collected outside RFR violates it. My position is that this binds the parties to
   that policy, and I am not one. That is my judgment, not a legal opinion, and the paper will say
   so.
2. *"A project whose central claim is auditability cannot rest on a source its own documentation
   would have to describe as policy-violating."* This confused auditability with platform
   approval. Auditability means a reader can see exactly where the data came from and check it.
   The paper will name the source, the exact extracts and date ranges, the download dates, and
   Reddit's stated policy, and it will state the tension openly. A disclosed tension is auditable.
   The July reasoning treated it as disqualifying.

Supporting reasons:

- **Research precedent.** Pushshift supported 100+ papers in its first four years, and 2025–26
  papers cite Arctic Shift in a standard form (`reading-list.md`, "Reddit archive precedent").
  This is a disciplinary norm, not a legal safe harbor.
- **No legitimate alternative exists for me.** RFR requires an accredited affiliation, an
  institutional email, an ethics letter, and a sponsor. Public archives are the only route by which
  an unaffiliated researcher can study Reddit at all. The 2026-07-26 "Note for the paper" still
  applies, and the paper documents that barrier.
- **Arctic Shift is still operating.** Reddit requested removal of the Pushshift archive from
  Academic Torrents in July 2026, but as of 2026-08-26 Arctic Shift was still publishing monthly
  updates, and I know of no action taken against it. This is evidence about access, not
  permission. It is also the strongest argument for collecting now (hard rule 8).

**Alternatives considered:**

1. *Keep the rejection.* Leaves the project with no Reddit source and the proposed direction with
   no data. The only remaining design would be the X leg.
2. *Rely on Ruths / Margolin data alone.* I asked them for the IDs and Labels, so the comment text would still have to come from an archive. **No response as of 2026-10-24 - likely not a viable pathway**
3. *RFR through a sponsor.* Ruled out on 2026-07-26 and nothing has changed.

**Consequences:**

- Hard rule 3 in `CLAUDE.md` is reworded to match this entry.
- **Collection started before this entry was written.** Earlier on 2026-09-27 I began downloading
  r/politics posts and comments for 2016-09-01 to 2016-12-31 from Arctic Shift, for R1. Posts
  finished (158,816 records, about 250 MB, about 18 minutes). Comments were still downloading at
  the time of writing (about 420k records after 43 minutes). The 2026-09-25 entry held that
  downloading is not use. The order is recorded here so it is not hidden.
- **Two problems found in the posts file on 2026-09-27:**
  (a) The latest post is 2016-12-30 23:53:08 UTC, so 2016-12-31 appears to be missing. The end
  date was probably treated as exclusive. Parekh's window is Sept–Dec 2016, so that day needs to be
  pulled again, and the comments file needs the same check once it finishes (hard rule 6).
  (b) The raw files carry `author` fields, which conflicts with hard rule 4. This is not decided
  here. See the PENDING entry below.
- The paper needs a data-provenance section covering everything above.

## 2026-09-27 — DECIDED: Snope-function direction adopted with R1 kill criteria; X-primary becomes the named fallback

*Drafted by Claude from my answers in the 2026-09-27 session. **Review status: Reviewed by me 2026-11-29; the κ ≥ 0.62 number was superseded on 2026-11-26.***

**Decision:** I adopt the direction in `direction.md`: automated classification of fact-check
citation *function* on Reddit public archives, built on Parekh, Margolin & Ruths (2020). This
resolves the 2026-09-14 PENDING entry. The X-primary claim-linked design (2026-07-26) stops being
the plan and becomes the named fallback.

**Why before R1, when the 2026-09-14 entry made R1 the gate.** The Winter Term proposal is due
2026-10-01 and should name a direction the log supports. My commitment is also broader than this
one design. I am certain I want a research project on the ML side of computational social science,
and this is the best-grounded version of that I have. If R1 goes badly I expect to reshape it into
something similar, not leave the area. So that R1 stays a real test, the results that would reopen this
decision are written down now, before any pilot item is labeled.

**R1 kill criteria.** Meeting any one of these requires a new log entry before any R2 work starts.
It does not reverse the direction automatically. It forces the choice to be made again, on the
record.

1. **Corpus.** The snope count for r/politics, Sept–Dec 2016, rebuilt from Arctic Shift is more
   than 20% off Parekh's reported r/politics count. Or fewer than 80% of the ~100 sampled snopes
   have a recoverable target (parent text present, not `[deleted]` or `[removed]`).
2. **Annotation.** My median labeling time is over 3 minutes per item after the first 25 items.
   Planning assumed 30–60 seconds. At 3 minutes, the 300+ item validation set alone takes 15+
   hours.
3. **Ceiling.** A zero-shot LLM reaches κ ≥ 0.62 (*Number superseded on 2026-11-26*) against my labels on the pilot items. On 100
   single-annotated items this is a signal, not a measurement, but it would undercut the
   instrument claim.
4. **Prior work.** PNAS Nexus 2(3): pgad018 or arXiv:2601.17601 ("Why They Link") already
   classifies the function of fact-check citations at scale.

A reopening would weigh three options: reshaping within this direction (a different slice or a
different typology), the X fallback, or another ML question from
`prior-work/starred-opportunities-review.md`.

**Alternatives considered:**

1. *Keep both open until R1 finishes*, as the 2026-09-14 entry planned. Rejected: R1 is about
   5 hours plus about 3 hours of reading, the proposal is due in four days, and a proposal naming
   an undecided direction is exactly what that entry warned against.
2. *Adopt with no kill criteria.* Rejected: R1 would become a formality, and the gate set on
   2026-09-14 would have been skipped rather than replaced.
3. *Withdraw the X design fully.* Rejected: it is audited and viable, and the Community Notes
   snapshot already exists. Keeping it as a named fallback costs nothing.
4. *Return to the X design.* Rejected. The August concern about contribution still stands.

**Consequences:**

- `direction.md` changes from PROPOSED to ADOPTED. No spec v3 exists yet, so `direction.md` and
  `START-HERE.md` carry the design until one does.
- The X-primary design and `archive/spec-v2-x-leg.md` are the fallback, not the plan. The 2.2 GB
  Community Notes snapshot stays and still has no backup (hard rule 7).
- R1 is the active work item and gets a plan in `docs/plans/`.
- **Ruths / Margolin.** Emailed 2026-09-25 (derek.ruths@mcgill.ca, dm658@cornell.edu), asking for
  the labeled pairs and for feedback on automating the typology, and asking them to forward it to
  Deven Parekh. No reply as of 2026-09-27. If none arrives by 2026-10-09, follow up with Ruths
  alone, then Margolin separately. R1 does not wait on it.
- Not settled here: corpus scope, the stack, and the target venue.

## 2026-09-27 — DECIDED: The primary contribution is the instrument, not a finding

*Drafted by Claude from `direction.md` and my answers in the 2026-09-27 session. **Review status:
Reviewed by me 2026-11-29; minor spelling changes, consequences and paper's central result superseded on 2026-11-09.***

**Decision:** The paper's primary contribution is a validated instrument, a classifier that
assigns snope function and reports its agreement with human labels next to the 0.62 human–human
κ. The longitudinal measurement across Reddit is the demonstration, not the headline. This settles
the sub-decision bundled into the 2026-09-14 entry and open item 6 in `START-HERE.md`.

**Reasoning.** I want research on the ML side of computational social science, and the instrument
is the ML contribution. The gap is documented rather than argued: Parekh, Margolin & Ruths said in
print that they labeled by hand for lack of computational tooling and that further research needs
it. An instrument's value also does not depend on the finding being new, which matters in a
neighborhood the prior-work scans found crowded (`reading-list.md`, Tier 2C).

**Alternatives considered:**

1. *Finding-primary.* The headline would be the long-run correction share, and the paper would be
   judged as computational social science on the novelty of that finding, with the classifier as a
   methods section. Rejected for the reasons above.
2. *Co-equal.* Rejected. A paper with two headlines has to defend both, and hard rule 1 already
   makes the instrument the thing that has to work first.

**Consequences:** The validation gate becomes the paper's central result, not just a precondition.
Part (b), the rebuilt Unspecified typology, stays secondary. (*central result of the paper superseded on 2026-11-09*) Venue choice should favor ML or NLP
venues that take applied instruments, which is still open.

## 2026-09-27 — PENDING: Usernames in raw Arctic Shift files — hard rule 4 against hard rule 7

> *Resolved 2026-09-29 by "Only a cleaned Parquet corpus is stored; raw pulls are temporary" (itself amended 2026-11-26 by "Keep a compressed raw archive of the Sep–Dec 2016 pull"). The text below is as written on 2026-09-27.*

**Status: PENDING — NOT DECIDED.**

**The problem.** Arctic Shift records include `author`, `author_flair_css_class`, and
`author_flair_text`. Hard rule 4 says author identifiers are hashed at ingestion and usernames are
never stored. Hard rule 7 says raw data is kept and backed up in dated copies. The files downloaded
on 2026-09-27 already store usernames on disk. Every backup made before this is settled copies
them again.

**Decision:** NOT DECIDED.

**Alternatives considered:**

1. *Keep raw files unmodified, local only, never committed or shared; hash at database ingestion.*
   Reword rule 4 to "usernames never enter the database or any derived or shared artifact." Keeps
   byte-exact reproducibility against the source.
2. *Rewrite the raw files with authors replaced by a salted HMAC before any backup, and discard
   the originals after recording checksums.* Meets rule 4 as written. Loses the exact match with
   the source files, which can only be downloaded again while Arctic Shift exists.
3. *Keep hashed copies as the working and backup set, and hold one unmodified original offline.*
   A middle path, but it still stores usernames.

**Consequences:** Settle this before the first backup of the Arctic Shift files and before
R2 ingestion. It also forces the author-hashing scheme (salted HMAC-SHA256, never logged) to get
its own entry.

## 2026-09-28 — PENDING: Hard rule 1 (validation gate) rewritten for classification

*Drafted by Claude from my answers in the 2026-09-28 session. **Review status: Reviewed by me 2026-11-29; section to be written.***

**Status: PENDING — NOT DECIDED.** I have chosen the shape of the new gate (option 3 below). The
thresholds are not set, and the rule does not change until they are.

**The problem.** Hard rule 1 in `CLAUDE.md` says no analysis runs until the instrument reaches
≥90% precision on a 300+ item hand-labeled evaluation set. That bar comes from spec v1 §6
(July 2026): *"Target precision above 90% before any analysis runs; false matches poison the time
series."* It was written for the claim-matching pipeline, where the question was yes/no (is this
post the debunked claim?) and precision could be raised by tightening the similarity and NLI
thresholds. It carried through `project-context-summary.md`, spec v2, and `CLAUDE.md`, and came
along unexamined when the direction changed on 2026-09-27. It was never logged.

Under the adopted direction it does not fit:

1. "Precision" is not defined for a six-category classifier until one picks per-class, macro, or
   a single category.
2. A classifier assigns every item a category. There is no threshold to trade recall for
   precision without letting the model abstain.
3. Human coders agreed at κ = 0.62. A model evaluated against labels that noisy is unlikely to
   reach 90% precision across six classes, and the adopted direction already treats model–human
   κ near 0.62 as at ceiling.

**Proposed rule (option 3).** No analysis until both of these hold on a 300+ item held-out
evaluation set, after which the configuration freezes and analysis runs only on the frozen
version:

- (a) **Agreement:** model–human Cohen's κ ≥ ___ , reported beside the 0.62 human–human κ.
- (b) **Correction class:** precision ≥ ___ and recall ≥ ___ on the Correction category, because
  the headline measurement is the correction share and errors there bias it directly.

> **To be written by me before this entry can be marked DECIDED:** the three numbers above, and
> whether the evaluation set is single- or double-coded. They are set **before R3 runs**, the
> same way the R1 kill criteria were set before any item was labeled, so the gate cannot be
> fitted to whatever the model scores.

**Decision:** NOT DECIDED. Until a DECIDED entry supersedes it, hard rule 1 stands as written in
`CLAUDE.md`. No analysis is scheduled before R3, so nothing is blocked yet.

**Alternatives considered:**

1. *Agreement gate only* (κ within a margin of 0.62). Matches the instrument claim, but a model
   can reach an acceptable κ while being systematically wrong on the one category the headline
   number depends on.
2. *Correction-class gate only.* Protects the headline number, but says nothing about whether the
   instrument works as a six-category classifier, which is the paper's primary contribution
   (2026-09-27, instrument-primary).
3. *Both.* Chosen as the shape of the rule.
4. *Keep ≥90% overall precision.* Rejected: undefined for this task, and likely unreachable on
   0.62-agreement labels for reasons unrelated to model quality.
5. *Aim to beat 0.62.* Rejected as a gate. With reference labels at 0.62 agreement, a model far
   above it more likely matches one coder's habits than outperforms people. The claim is
   human-level reliability, not better-than-human.

**Consequences:**

- Once DECIDED, `CLAUDE.md` hard rule 1 and the standing-rules table in `START-HERE.md` are
  reworded to match, and the rule stops being an unlogged standing rule.
- Settle before R3. The roadmap's R3 card carries this as an open conflict until then.
- The hard rule 1 references in archived documents (spec v1, spec v2, the Community Notes audit)
  are left as written; they describe the matching design.

## 2026-09-29 — DECIDED: R1 collection moves to an API script; all four months re-fetched after the browser tool was found to drop records

*Drafted by Claude from my answers in the 2026-09-29 session. **Review status: Reviewed by me 2026-11-29. Reference 2026-11-26 log entry for run results of extra entries from rate limiting.***

**Decision:** I collect the whole R1 window again (r/politics comments and posts, 2016-09-01 to
2016-12-31 inclusive) with a Python script against the Arctic Shift API: `/api/comments/search`
and `/api/posts/search`, with `sort=asc`, `limit=auto`, and no `fields` filter, paging forward by
`created_utc` in calendar-month chunks. The three files I downloaded with the browser tool on
2026-09-27 and 2026-09-28 are replaced. They are used once more, as the reference for the match
test, and then deleted. The plan is `docs/plans/r1-arctic-fetch.md`.

**Why: the browser tool loses records without reporting it.** On 2026-09-29, the 70 minutes where
my two browser-tool comment files overlap (2016-09-11 00:00 to 01:10 UTC) held 2,342 records
common to both, 8 found only in the first file, and 1 only in the second. The API returns all 9.
Seven were created in a second shared with other comments, which is the pattern of paging with
`after=` the last timestamp: comments that fall past a page break inside the same second are
skipped. The other two were created at exactly 00:00:00. The second file starts at 00:00:03,
which is the pattern of an exclusive `after` at the start boundary. The loss in that sample is
about 0.3%. I have not measured the loss rate across the whole files; the match test estimates it.
This also explains the 2016-12-31 missing from the posts file (2026-09-27, consequence (a)).

**Alternatives considered:**

1. *Keep the browser-tool files and fetch only 2016-10-11 onward with the script.* Saves about
   one night of downloading. Rejected: September to early October would keep a known silent loss,
   and the corpus would need two collection methods disclosed with a known gap between them.
2. *Keep using the browser tool.* Rejected for the loss above. It also has to be watched for
   about 4.5 hours per month of comments.
3. *Keyword search* (`body=snopes`). It times out on r/politics. On 2026-09-29 I got
   `{"data": null, "error": "Timeout. Maybe slow down a bit"}`.
4. *`/api/comments/tree`, one post at a time.* About 158k requests.

**Consequences:**

- **API behavior, probed 2026-09-29 and load-bearing for hard rule 6:** `after` and `before` are
  both exclusive, so an inclusive start `S` is requested as `after=S-1`. The script re-requests
  the last second it saw and de-duplicates on `id`, which prevents both losses above.
- **The match test is defined for an incomplete reference.** The script re-fetches
  2016-10-01 → 2016-10-02. Its ids must include every id in the browser-tool file. Every extra id
  must be confirmed by querying its second alone. A second fetch with `limit=100` must give the
  identical set. *Result: not yet run.* The number of extras is recorded here once it has run. (*Reference 2026-11-26 entry for run               results*)
- **Load on a volunteer-run server:** no more than two chunks at once, one second between
  requests, a User-Agent that names the project and my GitHub profile, backoff on 429s and on
  server timeouts, and a page size that drops to 100 after two timeouts in a row.
- Block 1.1 counts, taken before the files are deleted: `r_politics_comments.jsonl` has 428,482
  records, `r_politics_comments-sep-oct.jsonl` has 2,107,074, and `r_politics_posts.jsonl` has
  158,816.

## 2026-09-29 — DECIDED: Author identifiers pseudonymized: HMAC-SHA256 truncated to 16 hex characters

*Drafted by Claude from my answers in the 2026-09-29 session. **Review status: Reviewed by me 2026-11-29. No changes.***

**Decision:** Every `author` value becomes `author_hash` = HMAC-SHA256(key = `AUTHOR_HASH_SALT`,
message = the username in UTF-8), truncated to the first 16 hex characters (64 bits). This covers
`[deleted]` and bot accounts too; code that needs to recognize them hashes the known string with
the same key. Null stays null. The hashing runs inside the cleaning step, so no username is ever
written to the corpus. This is the author-hashing scheme that `START-HERE.md` lists as a gap in
the log.

**Alternatives considered:**

1. *Drop `author` at collection.* Rejected. I need to link comments by the same author: to
   cluster errors by author, since many comments from one person aren't independent; to detect
   self-replies; and to filter bots. Dropping the field can't be undone once the raw data is gone.
2. *The full 64-hex-character hash.* Rejected for size. For n distinct authors the chance of any
   collision is about n²/2⁶⁵: roughly 3 × 10⁻⁶ at 10 million authors, and about 7 × 10⁻³ at 500
   million. That is acceptable at any corpus size under discussion, and it should be revisited if
   the corpus scope ever becomes all of Reddit.
3. *An unkeyed SHA-256.* Rejected. Anyone could hash a known username and find that person's
   comments.

**Consequences:**

- **This is pseudonymization, not anonymization.** Bodies are public, searchable text. The paper
  says "pseudonymized" and makes no stronger claim (the spirit of hard rule 5).
- **The key is permanent.** If it is lost or changed, later pulls can't be linked to this corpus.
  It is backed up separately from the data before the first run, and it is never committed,
  logged, or written in the manifest.
- Once reviewed: the author-hashing gap in `START-HERE.md` is closed.

## 2026-09-29 — DECIDED: Only a cleaned Parquet corpus is stored; raw pulls are temporary; resolves the 2026-09-27 username PENDING

*Drafted by Claude from my answers in the 2026-09-29 session. **Review status: Reviewed by me 2026-11-29; author flair and raw file preservation superseded 2026-11-26.***

**Decision:** The script cleans each month as it is collected and stores **only** the cleaned
result, as one zstd-compressed Parquet file per kind (comments, posts) per month, under
`data/corpus/arctic_shift/<kind>/subreddit=politics/`. The raw `.jsonl` exists only while a chunk
is in progress. It is deleted after its SHA-256 has been recorded and the Parquet file has been
checked against it row by row. **The cleaning rules are fixed before the first run.** Changing
one later means collecting again, if Arctic Shift still serves the data.

**The rules** (the full tables, with the per-field evidence, are in the plan):

- **Kept unchanged**
  - comments: `id`, `body`, `link_id`, `parent_id`, `score`, `controversiality`,
    `distinguished`, `stickied`, `gilded`
  - posts: `id`, `title`, `selftext`, `url`, `domain`, `num_comments`, `score`, `gilded`,
    `distinguished`, `locked`, `link_flair_text`, `link_flair_css_class`, plus `media` as JSON
    text
- **Transformed without loss**
  - `author` → `author_hash` (previous entry)
  - `created_utc` and `retrieved_on` → UTC timestamps
  - `edited` → `is_edited` plus `edited_utc`
- **Dropped, but only after every row passes a check that the field is derivable or constant.**
  A single failure stops the run.
  - both kinds: `name` (= prefix + `id`), `ups` (= `score`), `subreddit` and `subreddit_id`
    (always politics / t5_2cneq; the subreddit moves to the folder path)
  - comments: `permalink` (= `/r/politics/comments/{link_id}/{id}`)
  - posts: `downs` (always 0), `is_self` (= `domain == "self.politics"`), and `archived`,
    `contest_mode`, `hide_score`, `quarantine`, `saved`, `spoiler`, `stickied` (always false)
- **Dropped, as a loss I chose**
  - author flair on both kinds: user-written and possibly identifying. 16 of 300k comments have
    it, and 4.7% of posts. (*superseded on pipeline creation: reference 2026-11-26 flair entry*)
  - posts: `permalink` (loses only the title slug), `over_18` (140 posts), `upvote_ratio`
    (always 1 in this archive), `preview`, `post_hint`, `secure_media`, `media_embed`,
    `secure_media_embed`, `thumbnail`
- **No row is ever dropped.** Deleted and removed bodies are kept, since R1 criterion 1b measures
  them, and bots are kept. A field Arctic Shift adds or removes stops the run, rather than being
  dropped without notice.

**What this resolves:** the 2026-09-27 PENDING on usernames in raw files, in favor of option 2 in
an extended form. The raw files are never kept or backed up, and their checksums are. Options 1
(keep raw, hash at ingestion) and 3 (keep one unmodified original offline) are rejected. (*superseded on pipeline creation: reference 2026-11-26 archive entry*)

**Alternatives considered:**

1. *Two tiers: a raw zstd archive kept locally, plus the cleaned corpus.* Any rule could be
   changed later without collecting again. Rejected: I don't have the disk to hold both once the
   corpus reaches 50+ GB. For R1 alone both would fit (about 1 GB compressed raw), but I would
   rather fix the rules now than build a layout I'd have to abandon at scale.
2. *Raw JSONL in zstd, one frame per page, written during the fetch.* It is crash-safe, but it
   costs bytes permanently and still leaves all the cleaning to be done afterwards.
3. *Cleaned JSONL in zstd instead of Parquet.* Rejected: every analysis would have to parse every
   line of JSON. Parquet lets me read only the columns I need and skip row groups by date.
4. *Filtering rows in the script* (bots, deleted bodies, snopes only). Rejected: those choices
   depend on the codebook (week-03 Block 2.3), which doesn't exist yet, and dropped rows could
   never be recovered.

**Consequences:**

- **The cleaning code is now as load-bearing as the data.** A bug in it destroys information
  permanently. That is why each dropped field is checked on every row, and why the Parquet file is
  checked against the raw before the raw is deleted. It is also why a rule change means a new
  entry here and new tests, never an edited check.
- **Hard rule 7:** the corpus holds no usernames in any field, so it can be backed up, subject to
  the body-usernames PENDING below. The browser-tool files are deleted once the corpus is verified,
  and their checksums are recorded as superseded.
- `pyarrow` becomes a dependency.
- *Not decided:* the zstd level. It is set by measuring in the plan's Step 10 and logged then.
- Once reviewed: `CLAUDE.md` hard rule 4 and `START-HERE.md` open item 1 are updated.

## 2026-09-29 — PENDING: Usernames inside comment bodies: hard rule 4 cannot be met as written

> *Resolved 2026-11-26 by "Usernames inside comment text are left as written". The text below is as written on 2026-09-29.*

*Drafted by Claude from the 2026-09-29 session. **Review status: Reviewed by me 2026-11-29.***

**Status: PENDING — NOT DECIDED.**

**The problem.** Hard rule 4 says usernames are never stored. The cleaned corpus hashes `author`,
but it keeps `body`, `title`, and `selftext` as written, and those contain `/u/name` mentions,
quoted replies, and people addressed by name. The same text goes into the week-03 labeling CSV
(Block 4) and to a third-party model (Block 6). The week-03 plan wrongly says that text has no
usernames.

**Decision:** NOT DECIDED.

**Alternatives considered:**

1. *Reword hard rule 4* to "author identifiers are pseudonymized, and text is stored as written."
   It is honest and costs nothing.
2. *Mask `/u/name` patterns during cleaning.* It removes the explicit mentions, but not names in
   plain text. It changes the text the classifier sees, and like every cleaning rule it is
   permanent once the raw data is gone. **So it has to be decided before the first real run**,
   or it can only ever be applied to the Parquet text afterwards.
3. *Leave it as it is and disclose it in the paper.*

**Consequences:** Settle this before the plan's Step 11 (the real runs), because option 2 changes
the cleaning rules. Until it is settled, whether the corpus may be backed up is open too, and
backing it up is the quickest way to meet hard rule 7.

## 2026-11-09 — DECIDED: Claude builds the data pipelines; I write the code the paper has to justify

*Drafted by Claude from my message in the 2026-11-09 session. **Review status: Reviewed by me 2026-11-29; minor rewording.***

**Decision:** I am changing the rule in `CLAUDE.md` that all of the code should be mine. Claude
builds the data pipelines: downloading, cleaning, and storing the data, plus helper tools and
their tests. I write the code that has to be justified in the paper: what counts as a snope, how
items are sampled, how results are scored, and the classifiers. The paper's prose stays mine.

**Why.** I have not worked on the project in weeks. A large reason is that it was held up by
a large coding task in an area I have little or no experience in (processing data at scale), and
that task has little to do with machine learning.

**Alternatives considered:**

1. *Keep the rule that I write everything.* I would learn data engineering as well. The
   2026-11-09 audit's estimate is that at 4–5 hours a week the project would likely not finish
   this school year.
2. *Have Claude write all of the code.* Not chosen. The code behind the paper's claims is the
   part I need to be able to explain and defend.

**Consequences:**

- `CLAUDE.md`, "How to work with James here," is reworded to match.
- `plans/r1-arctic-fetch.md` says "James writes the code." That line no longer applies. The plan
  stands as the specification Claude builds from.
- I review what Claude builds and should be able to say what each piece does.
- The paper should say which parts were built with AI help.

## 2026-11-09 — PENDING: The demonstration and the data scope: test the fact-check-link shortcut against Bond & Garrett (2023)

*Drafted by Claude from my messages in the 2026-11-09 session. **Review status: Reviewed by me 2026-11-29. Model application pathway doesn't need to be decided until the model is created.***

**Status: PENDING — NOT DECIDED.** I like this angle and expect to adopt it. That is a lean, not
a decision.

**The proposal.** Several larger studies count replies that link to a fact-checking site and
assume the link says something about the post being replied to. None checked what the reply was
doing. The finished classifier would be used to measure how often that shortcut is wrong, and to
see whether the main result of Bond & Garrett (*PNAS Nexus*, 2023) holds once it is fixed. The
data scope would be political Reddit posts, 2016–2018, matching their study. This would replace
the twenty-year measurement as the demonstration named in the 2026-09-27 instrument entry. The
classifier, the labels, and the stages stay the same. The reading behind it is in
`prior-work/scan-2026-11-09.md`.

**Decision:** NOT DECIDED.

**Alternatives considered:**

1. *Keep the long-run measurement as the demonstration.* The 2026-11-09 audit found that the
   plan never reached a twenty-year data set, and that the paper's case depended on it.
2. *Adopt the shortcut test.* I think commenting on larger studies with a tool built from a
   different paper is worth more than extending a paper with few citations.

**What settles this:**

- I read Bond & Garrett's methods myself.
- The codebook shows whether Parekh's categories can answer "is the link about the post."
- Stage 1 (the Pilot) passes.

**Consequences if adopted:** decision E in `START-HERE.md` is answered. Some labels have to come
from 2016–2018 data outside r/politics. `direction.md` is updated to match.

## 2026-11-26 — DECIDED: Usernames inside comment text are left as written; resolves the 2026-09-29 PENDING

*Drafted by Claude from my answer in the 2026-11-26 session (decision A in `START-HERE.md`).
**Review status: Reviewed by me 2026-11-29. No changes.***

**Decision:** `body`, `title`, and `selftext` are stored exactly as written, including `/u/name`
mentions and names in plain text. Comment and post text is never released. What leaves this
project is comment and post IDs, labels, and counts, from which anyone with archive access can
look the text up.

**Alternatives considered:**

1. *Mask `/u/name` patterns during cleaning* (option 2 of the 2026-09-29 entry). Rejected: it
   misses names written in plain text, so it would not make the text username-free. It also
   changes what the classifier reads, so the classifier would see different text from what
   people on Reddit wrote.
2. *Leave it unaddressed and only disclose it* (option 3). Rejected in favor of a rule that says
   what may and may not leave the project.

**Consequences:**

- Hard rule 4 now reads: author identifiers are pseudonymized at ingestion; text is stored as
  written and never released. `CLAUDE.md` is updated to match.
- The cleaning rules do not change. The pipeline can be built.
- The corpus can be backed up under hard rule 7, to storage only I control.
- **Not decided here:** whether sending text to a third-party model for the Pilot's zero-shot run
  (week-03 Block 6) counts as releasing it. Settle that before Block 6.

## 2026-11-26 — DECIDED: Keep a compressed raw archive of the Sep–Dec 2016 pull, with `author` hashed; amends the 2026-09-29 cleaned-only entry

*Drafted by Claude from my answers in the 2026-11-26 session (decision B in `START-HERE.md`).
**Review status: Reviewed by me 2026-11-29; minor rewordings and <1.5 GB condition met: 809 MB***

**Decision:** Each chunk's raw pull is kept as a zstd-compressed `.jsonl` alongside the cleaned
Parquet file. It keeps every field Arctic Shift returned, unchanged, except `author`, which is
replaced by the same `author_hash` used in the corpus. The SHA-256 of the true raw download is
still recorded. My rule: keep the archive if it is about 1 GB, and don't otherwise. "About 1 GB"
means **at most 1.5 GB** for the four months. Measured: zstd compresses the 30-day Sep–Oct
browser-tool comment file from 1.34 GB to 161 MB, which projects to about 0.7–1.0 GB. November is
projected, not measured, so the archive is kept **on condition**: after the first overnight run,
which includes November, the projected total is checked. If it is over 1.5 GB, the pipeline stops
before the second night and this is readdressed. Nothing is deleted automatically.

**Alternatives considered:**

1. *Delete the raw after verifying it* (the 2026-09-29 decision). Every cleaning rule stays
   permanent. Rejected for this pull: at about 1 GB, the cost of being able to reverse a cleaning
   mistake is small.
2. *Keep the raw byte for byte, usernames included.* Rejected: it breaks hard rule 4, which is
   the problem the 2026-09-29 entry was written to solve.

**Consequences:**

- Cleaning rules can be revised later from the archive without collecting again. A revision is
  still a new entry here.
- The archive keeps author flair, which the corpus drops. Flair is not a username, so hard rule 4
  holds. Like all text, it is never released.
- If the hash key is lost, the archive cannot be re-hashed from names. Backing up the key stays
  necessary.
- **Scope:** this covers the Sep–Dec 2016 r/politics pull only. The 2026-09-29 entry rejected a
  raw archive at the 50+ GB scale, and that still stands. Any larger pull (decision E) gets its
  own size estimate and the same test.
- The plan (`plans/r1-arctic-fetch.md`) changes: the temp `.jsonl` is compressed into the archive
  and checked before it is deleted.

## 2026-11-26 — DECIDED: Author flair is kept in the cleaned corpus; corrects the evidence in the 2026-09-29 cleaned-only entry

*Drafted by Claude from my answer in the 2026-11-26 session. **Review status: Reviewed by me 2026-11-29. No changes.***

**Decision:** `author_flair_text` and `author_flair_css_class` are kept, unchanged, as nullable
string columns in both the comment and the post tables. This reverses the "dropped, as a loss I
chose" rule for flair in the 2026-09-29 entry.

**Why the earlier rule was wrong.** It rested on "16 of 300k comments have it." That sample was
the first 300k rows of the Sep–Oct file, all from before October. Counted over the whole file,
4.9% of comments have flair, and about 13.5% from 2016-10-01 onward. Posts: 4.7%, as logged.
Flair is a self-chosen label, often partisan, so it may matter to a study of how partisans use
fact-checks.

**Alternatives considered:**

1. *Keep dropping it, with the evidence corrected.* Rejected: at 13.5%, it is not a rounding loss.
2. *Keep it only in the raw archive.* Possible, since the archive keeps it either way, but every
   later use would mean reprocessing the archive.

**Consequences:**

- Comments have 16 columns, not 14. Posts have 20, not 18.
- Flair is user-written text. Under the first 2026-11-26 entry it is stored as written and never
  released. It is not a username, so hard rule 4 holds.
- The remaining evidence in the 2026-09-29 tables came from the same 300k sample for comments.
  The pipeline checks every "dropped, checked" rule on every row, so a wrong claim there stops the
  run instead of losing data.

## 2026-11-26 — DECIDED: The collection script passes the match test and is cleared for real runs

*Drafted by Claude from the 2026-11-26 session. **Review status: Reviewed by me 2026-11-29.***

**Decision:** The fetch script (`python -m pp.arctic_fetch`) is cleared to collect the four
r/politics months, per `plans/r1-arctic-fetch.md` Step 8.

**Result, on the window 2016-10-01 00:00 to 2016-10-02 00:00 UTC:**

- The script found 46,732 comments, and the browser-tool file 46,574. Every browser-tool id is in
  the script's set.
- **The 158 extras (0.34%) are the measured size of the browser tool's loss.** All 158 sit at a
  second shared with another comment, which is the page-break loss. None sit at the window start;
  that boundary is not tested here, because the browser-tool file does not start on Oct 1. Each of
  the 158 came back when its second was queried alone.
- A second fetch at `limit=100` gave the identical set of ids. A third fetch, killed mid-run with
  SIGTERM after 34 pages and then resumed, also gave the identical set, with no duplicate lines.
- 20 records chosen at random from both sets were equal field by field.
- In the `auto` run (the one log kept), the server returned 65 timeouts (HTTP 422). All were
  retried, none reached the 8-failure limit, and the limit dropped to 100 as designed. Even before
  that, `auto` was returning 100 per page. Timeouts in the other runs were not counted.

**Alternatives considered:** none. This step was a gate, not a choice.

**Consequences:**

- Collection rate is about 2.6 s per page of 100, so a comment month takes about 15 h, not the
  one night the plan assumed. The four months take about 30 h with two processes in parallel.
- The match-test raw files were deleted after the D11 measurement. One log was kept, in
  `data/staging/`.

## 2026-11-26 — DECIDED: κ = 0.62 is a reference point, not the ceiling; the ceiling is the agreement I measure with a second labeler

*Drafted by Claude from my answers in the 2026-11-26 session. **Review status: Reviewed by me 2026-11-29.***

**Decision:** Parekh, Margolin & Ruths's κ = 0.62 stops being the ceiling the classifier is
judged against. It is reported as a reference point: the only published agreement figure for
this task. The ceiling is the agreement between me and a second labeler, measured in Stage 3
(Labels) on 100–150 pairs we each label without seeing the other's answers, using my codebook on
my data. The classifier's pass bar (hard rule 1) is set against that number, not against 0.62.

**Why 0.62 does not work as a ceiling:**

1. **It is uncertain.** It comes from 100 double-coded items. Claude's rough estimate of the range
   it could plausibly fall in is 0.49 to 0.75, too wide to aim at.
2. **It belongs to someone else's labeling.** It measures how well their two coders agreed with
   their rules on their sample. My codebook is my reading of their paper, my labelers are
   different people, and my data may cover different communities and years.
3. **κ moves with the category mix.** κ removes the agreement expected by chance, and that depends
   on how common each category is. A sample with more Corrections gives a different κ even when
   the labelers are equally careful.
4. **It is not even a hard limit.** A program is scored against one labeler's answers, and it can
   match that person more closely than a second person would by learning that person's habits. A
   model–human κ above the human–human κ is a warning sign, not a win.

**Alternatives considered:**

1. *Keep 0.62 as the target.* No extra labeling, but it rests on 100 items and someone else's
   rules, and a reviewer can take it apart.
2. *Drop 0.62 entirely.* Simpler, but it loses the only outside comparison. It also loses a
   check on my codebook: if my human–human κ lands near 0.62, my rules reproduce theirs, and if it
   lands far away, the paper has to say the codebooks differ.

**What this supersedes, in part.** Past entries are left as written. These parts no longer hold:

- **2026-09-27, direction adopted:** kill criterion 3's threshold ("a zero-shot LLM reaches
  κ ≥ 0.62"). The criterion stays; its new wording is decision D in `START-HERE.md`, settled
  before any Stage 1 labeling.
- **2026-09-28, hard rule 1 (PENDING):** the reasoning that "treats model–human κ near 0.62 as at
  ceiling," and alternative 1's "κ within a margin of 0.62." The shape chosen there (an agreement
  gate plus a Correction-class floor) stands. The κ threshold is now set relative to my own
  human–human κ. The numbers stay blank until Stage 3 measures it.
- The 2026-09-14 entry calls 0.62 the "agreement ceiling." That entry is resolved; this note is
  for the record only.

The 2026-09-27 instrument entry reports model–human κ "next to the 0.62 human–human κ." That
still holds, as a reference.

**Consequences:**

- The paper reports three agreement numbers together: my human–human κ, the classifier against
  each labeler separately, and 0.62 as the published reference.
- A second labeler is required, not optional. Without one there is no ceiling to report.
- `START-HERE.md` decisions D and G, its word list, `README.md`, `direction.md`, and the Stage 1
  plan are updated to match.

## 2026-11-28 — DECIDED: The corpus is what Arctic Shift served at collection; 78 comments removed from the source since the browser download are not restored

*Drafted by Claude from my answer in the 2026-11-28 session. **Review status: Reviewed by me 2026-11-29.***

**Decision:** The corpus holds what Arctic Shift returned when the pipeline collected it
(2026-11-26 to 2026-11-28). Comments that were in the September browser-tool files but are no
longer served by Arctic Shift are counted as removed from the source. They are not restored from
the old files.

**What the Step 12 check found:**

- Every comment and post in the corpus passed the cross-month checks: row counts match
  provenance, every `created_utc` is inside its month, and no `id` repeats. That covers 8,498,478
  comments and 159,399 posts.
- Every browser-tool post id is in the corpus. Of the browser-tool comment ids (Sep 1 to Oct 10),
  **78 are not**: 2 in `r_politics_comments.jsonl` and 76 in `r_politics_comments-sep-oct.jsonl`.
  That is about 0.003%.
- **These 78 are gone from the source, not lost by the pipeline.** Each one's second was queried
  from Arctic Shift on its own on 2026-11-28. The API returned none of the 78, and for every one of
  those seconds it returned exactly the comment ids the corpus holds.
- They come from 6 authors, and 65 come from one. That pattern fits authors who had their accounts
  or comments removed from the archive. None of the 78 was marked `[deleted]` or `[removed]` in
  the old files.
- The corpus also holds ids the old files lack: 0.31% and 0.71% more for the two comment files,
  and 0.01% more for posts. This is in line with the browser tool's page-break loss measured in the
  match test (0.34%).

**Alternatives considered:**

1. *Restore the 78 from the browser-tool files.* This would mix two sources with different
   collection dates and keep comments their authors most likely asked to have removed. It would
   also mean carrying records from files that hold plain usernames.
2. *Stop and treat it as a pipeline fault.* Ruled out by the re-query: the API's count at each of
   those seconds matches the corpus, so nothing the source still serves is missing.

**Consequences:**

- The corpus report (`python -m pp.corpus_report`) re-queries the second of any browser-tool id
  missing from the corpus. An id the API still returns is a pipeline miss and stops the report. An
  id it no longer returns, at a second whose ids match the corpus, is listed in `MANIFEST.md`
  as removed from the source, with the date it was checked.
- The paper's data section says the corpus reflects Arctic Shift as of late November 2026, and
  gives this count.
- If the Pilot ran on the old files (decision C), it would include comments that have since been
  removed. That is one more reason to delete those files once C is settled.

## 2026-12-18 — DECIDED: The Pilot runs on the Arctic Shift corpus, not the browser-tool files (decision C)

*Drafted by Claude from my instruction in the 2026-12-18 session. **Review status: Reviewed by me 2026-12-23.***

**Decision:** Stage 1 (the Pilot) reads only the corpus in `data/corpus/arctic_shift/`, collected
2026-11-26 to 2026-11-28 and described in its `MANIFEST.md`, which I reviewed on 2026-12-18. The
four browser-tool files in `data/raw/` are superseded. No Stage 1 step reads them.

**Why:**

- **They cannot answer kill criterion 1.** The browser-tool comment files stop at 2016-10-10.
  Criterion 1 counts snopes across September–December 2016.
- **They miss comments.** The browser tool lost 0.31–0.71% of comments at page breaks (match test,
  2026-11-26; Step 12 comparison in the manifest).
- **They hold 78 comments since removed from the source.** The 2026-11-28 entry decided not to
  restore these. Running the Pilot on the old files would bring them back in.
- **They hold plain usernames.** The corpus has `author` hashed (hard rule 4).
- The Pilot plan's code already reads the Parquet corpus.

**Alternatives considered:**

1. *Run the Pilot on the browser-tool files.* Their one advantage was being on hand before
   collection finished. That no longer applies.
2. *Run it on both.* The Step 12 comparison already measured how the two differ. A second Pilot
   would cost hours and add nothing the paper needs.

**Consequences:**

- The four files listed under "Superseded files" in `MANIFEST.md` may be deleted by hand. Their
  sizes and sha256s are recorded there and were re-checked against the files on 2026-12-18.
  `data/raw/community_notes/` is not one of them. It is the X fallback's snapshot and stays.
- Once they are deleted, fetch plan Step 12 is done, and so is Pilot Block 1.
- The 2026-11-09 rough check (about 3,800 snopes, 94% of targets readable) ran on the old files.
  It is not a result. Pilot Blocks 3–4 replace it with counts from the corpus.
- `python -m pp.corpus_report` compares the corpus against the old files. Once they are gone, it
  reports each one as absent. The comparison stands as run on 2026-11-28 and recorded in the
  manifest.

## 2026-12-18 — DECIDED: Kill criteria 1 and 3 reworded (decision D); amends the 2026-09-27 direction entry

*Drafted by Claude from my instruction in the 2026-12-18 session. **Review status: Reviewed by me 2026-12-23.***

**Decision:** Two of the four Stage 1 kill criteria set on 2026-09-27 are reworded. This happens
before any Pilot item is labeled, so the new wording is still set in advance. Criteria 2
(labeling time) and 4 (prior work) are unchanged.

**Criterion 1 (Corpus), new wording:**

- **1a, the count.** The snope count for r/politics, September–December 2016, is compared with
  Parekh's r/politics count. Each difference between my counting rules and theirs that their
  paper lets me identify is named: what is counted (comments, links, or pairs), which fact-check
  sites, how duplicates are handled, which months, and comments deleted or removed since their
  collection. Where the corpus allows, I recount under their rule to show how much of the gap that
  difference accounts for. **The criterion is met if the part of the gap that no named difference
  accounts for is more than 20% of Parekh's count.** The size of the raw gap no longer decides it.
- **1b, recoverability.** Unchanged: met if fewer than 80% of the ~100 sampled snopes have a
  recoverable target.

**Criterion 3 (Ceiling), new wording:** At least three days after labeling the 100 Pilot pairs, I
relabel 30 of them, chosen with a fixed seed and shown in a new shuffled order, without seeing my
first labels. My **self-agreement** is κ between my two passes on those 30. The zero-shot model's
agreement is κ between its labels and my first-pass labels on **the same 30**. **The criterion is
met if the model's κ is at least my self-agreement κ minus 0.10.** The model's κ on all 100 items
is reported too, but it does not decide the test. Meeting the criterion means the Stage 4 plan
changes: the zero-shot model has to be treated as a serious candidate for the instrument, not
only as one row in the comparison table.

**Why:**

- **Criterion 1's 20% bar tested the wrong thing.** It was meant to check that Parekh's data can
  be rebuilt. A gap caused by counting comments where they counted pairs, or by comments deleted
  since their collection, says nothing about that, and the 2026-11-09 rough check suggests the count may differ
  for those reasons. An explained gap is a description of the data. An unexplained one is the
  warning the criterion was written for, so the 20% bar now applies to that part only.
- **Criterion 3 lost its number on 2026-11-26** (κ = 0.62 is a reference, not a ceiling). The
  real ceiling, my agreement with a second labeler, does not exist until Stage 3. Self-agreement
  is the only ceiling available in the Pilot: a model cannot be expected to agree with me more
  than I agree with myself.
- **The same 30 items for both numbers.** κ moves with the category mix (2026-11-26 entry, reason
  3). Scoring both on the same items keeps that from deciding the comparison.
- **The 0.10 margin.** On 30 items, either κ can move by about that much by chance. Decision D's
  "about as well as you match yourself" means within that noise. Both numbers are signals, not
  measurements.

**Alternatives considered:**

1. *Keep 1a's 20% bar on the raw count.* It would likely fail on a counting difference, forcing a
   reopening that tests nothing.
2. *Drop 1a.* Loses the only check that this corpus looks like theirs.
3. *Give criterion 3 a new fixed κ number.* No number has a basis now that 0.62 is only a
   reference.
4. *Leave criterion 3 until Stage 3's second labeler.* Stage 1 would end without testing it, which
   defeats testing before Stage 2.
5. *Relabel all 100.* A tighter self-agreement number, at about three times the relabeling time.
   Thirty is enough for a signal.

**What this supersedes, in part.** The 2026-09-27 direction entry is left as written. Its
criteria 1 and 3 now read as above. The rest of that entry stands, including the rule that meeting
any criterion requires a new log entry before Stage 2 work, rather than ending the direction.

**Consequences:**

- Pilot Block 5 gains a relabel sitting of about 15 minutes, at least three days after the first
  pass, written to a separate file so the first labels are not visible. Block 6 computes both κ
  values on the 30. The Block 7 results table changes rows 1a and 3.
- The results note records the reconciliation for 1a: each named difference, the recount where
  possible, and the unexplained remainder.
- The 0.10 margin and the 20%-of-remainder bar are Claude's proposed numbers and are part of
  this entry's review.

## 2026-12-26 — DECIDED: The Pilot counts only Snopes and PolitiFact links; .gov links join in the later analysis

*Drafted by Claude from my messages in the 2026-12-26 session. **Review status: Reviewed by me 2026-12-26; added potential for future cites to be added.***

**Decision:** In the Pilot, a snope is a reply that links to snopes.com or politifact.com, the same
two sites Parekh, Margolin & Ruths used. For the analysis after the Pilot, replies that link to
.gov websites are included too. Any other potential concrete-evidence cites may be included in the future, as well.

**Why:** A .gov site does not publish fact-checks, but it is a concrete source of information, and
people use it to refute claims. Counting only fact-checking sites misses those corrections. The
Pilot leaves them out so its count and labels can be compared with Parekh's.

**Alternatives considered:**

1. *Include .gov in the Pilot.* About 12,200 r/politics comments from September–December 2016 link
   to .gov and to neither fact-checking site, against about 10,300 that link to Snopes or
   PolitiFact (a quick count by Claude, not a result). Most of the Pilot would be pairs Parekh
   never counted.
2. *Leave .gov out entirely.* Simpler, but it misses the corrections described above.

**Consequences:**

- The link matcher (Pilot Block 3) looks for the two fact-checking sites only.
- Some hand-labeled pairs have to be .gov pairs before the classifier is used on them. Otherwise
  its score says nothing about them.
- **Not decided:** whether .gov replies are called snopes or get their own name, and whether their
  results are reported separately. Bond & Garrett (2023) did not study .gov links, so a test of
  their result (decision E) needs the fact-checking sites on their own.

## 2026-12-28 — DECIDED: What counts as a link to a fact-checking site

*Drafted by Claude from the 2026-12-28 session. **Review status: Reviewed by me 2026-12-29.***

**Decision:** A comment counts as linking to snopes.com or politifact.com if it contains a web
address whose host is one of those sites or a subdomain of one, and the address either starts with
`http://`, `https://` or `www.`, or has a `/` after the host. So `snopes.com/x` counts and
`snopes.com` alone does not. An archive address that contains a full `http` link to either site
counts.

**Why:** An address with a path points at a particular page even when `http` is left off. A bare
site name talks about the site and cites nothing, so there is no fact-check to label against the
target. An archived copy still points readers to the fact-check.

**Alternatives considered:**

1. *Require `http` or `www.`* Simpler, but it misses links typed without them.
2. *Count any mention of the domain.* Counts comments about the sites themselves.
3. *Count any address that contains the domain as text.* Also counts lookalike hosts such as
   notsnopes.com and searches such as `google.com/search?q=snopes.com`.

**Consequences:**

- Implemented in `has_fact_check_link` (`src/pp/snopes.py`), which returns yes or no and not which
  site, since Parekh reports only a total for each community.
- Parekh does not state how links were matched, so this may account for part of any gap between
  the two counts (stop condition 1).
- Links that hide the site's name, such as shortened or short-form archive addresses, are not
  counted.
- Known false positive: "snopes.com/PolitiFact", with `/` meaning "or", counts.

## 2026-12-29 — DECIDED: Kill criterion 1a is met; the direction continues, and comparisons with Parekh's counts carry a caveat

*Drafted by Claude from my instruction in the 2026-12-29 session. **Review status: Reviewed by me 2026-12-29; minor rewordings. Claude
then reworded the post-count and link-rule bullets the same day; both reviewed by me same day.***

**Decision:** Kill criterion 1a (2026-12-18 wording) is met. My rule finds 10,120 snopes in
r/politics, September–December 2016. Parekh reports 8,084. The gap is 2,036 snopes, 25.2% of their
count. No difference that their paper lets me identify accounts for any of it, so the whole gap
is unexplained, and that is over the 20% limit. The 2026-09-27 entry says that meeting a criterion
means the direction is chosen again on the record. I choose to continue with the adopted
direction. The criterion is not reworded, and the result stays recorded as a fail in
`docs/pilot/results.md`.

**What is known about the gap:**

- **The post counts match.** I have 159,399 submissions against their 159,403, and 8,498,478
  comments against their 8,499,965 (their Table 1). The text does not fully match: see the bullet
  on deleted text.
- **The paper does not say how snopes were counted.** It gives one sentence: posts that "contain
  a URL that points to" either site (p. 146). It does not state how a link was matched, what
  happened to repeated comments, bot comments or links inside quoted text, or when the data was
  collected.
- **My link rule being loose explains little.** A rough check by Claude on 2026-12-29 (not a result) recounted
  `snopes.jsonl` under the strictest link rule I could defend: the address must start with
  `http://` or `https://`, the host must be exactly `snopes.com`, `www.snopes.com`,
  `politifact.com` or `www.politifact.com`, and the link must sit outside quoted lines. That
  leaves 9,931 snopes. It removes 189 of the 2,036, and the gap is still 22.8%. This does not
  rule out Parekh's method missing links that mine finds. For example, 3,950 of my snopes have
  their link only in Reddit's `[text](url)` format, which a simpler matcher could miss (also a
  rough check). Nothing in the paper shows that this happened.
- **Repeated comments are a guess.** Counting repeated text once and one snope per target removes
  924 and leaves 9,196. The paper does not say Parekh did either.
- **Deleted text pushes the other way.** My copy has 700,822 posts and comments whose text was
  deleted or removed. Theirs had 334,878. A snope whose text is gone cannot be found, so my rule
  run on their copy would likely have found more than 10,120.
- **Dropping deleted targets does not explain it.** Their Table 6 labels 112 of the 1,600
  r/politics pairs as having a deleted target. If that sample was drawn from the 8,084, the 8,084
  still includes snopes whose target was deleted.
- The cause of the gap is unknown.

**Why I continue:**

- Criterion 1 was written to check that Parekh's data can be rebuilt. The corpus can: the post counts
  match theirs to within 0.02%. What cannot be rebuilt is their list of snopes, and the reason is that
  the paper does not give the rule, not that data is missing.
- The paper's main result does not use their count. It is how closely a program agrees with my
  labels, on snopes found by my rule, and that rule is written down (2026-12-28). Their κ = 0.62
  is already only a reference (2026-11-26).
- The 2026-09-27 entry lists three options for a reopening: reshape within this direction, the X
  fallback, or another question. None of them would explain the gap or remove it.

**Alternatives considered:**

1. *Reopen the direction.* Rejected for the three reasons above.
2. *Reword criterion 1a so the result passes*, for example by treating the repeated-comment
   recounts as an explained difference, which would bring the remainder to 13.8%. Rejected: the
   paper does not support those recounts, and changing a bar after seeing the result is what
   setting it in advance was meant to prevent.
3. *Pause the Pilot until the authors answer.* Rejected: they have not replied since 2026-09-25,
   and Pilot Blocks 4–7 do not depend on their answer.

**Consequences:**

- The paper cannot say it rebuilt Parekh's set of snopes. It builds on their typology. It does not
  replicate their data set.
- Every comparison with their numbers carries this caveat: my snopes and theirs are different
  sets of comments. Mine is about 25% larger, and I cannot tell which comments are the extra ones.
  If my category shares differ from their Table 6, the cause could be which comments were counted
  and not the labeling.
- Criterion 1a could not tell "their method is not written down" from "my data differs." The
  first could have been seen in the paper before the count was run. Future checks against a
  published number should first confirm that the paper states how the number was made.
- `docs/pilot/results.md` is corrected: its link-matching row said "Likely, but not verifiable."
- The link recount stays a rough check until I add it to `scripts/count_snopes.py` myself.
- This entry covers criterion 1a only. Criteria 1b, 2, 3 and 4 are still to be tested, and Stage 2
  work still waits on the rest of the Pilot.
- **Not decided:** whether repeated comments are counted once when the Pilot pairs are sampled.
  813 of the 10,120 rows are 199 repeated texts, and one text appears 117 times. The codebook
  currently keeps them all.
- **Not decided:** whether to send the authors a narrower question (how links were matched,
  whether repeats were dropped, or the snope IDs alone).

## 2026-12-30 — DECIDED: Repeated comments are all kept when the Pilot pairs are sampled (decision J)

*Drafted by Claude from my messages in the 2026-12-30 session. **Review status: Reviewed by me 2026-12-30.***

**Decision:** The 100 Pilot pairs are sampled from all 10,120 snopes. A comment whose text repeats
another comment's text is not dropped. This settles the first "Not decided" item in the 2026-12-29
entry. It covers the Pilot only.

**Why:** 813 of the 10,120 snopes are 199 repeated texts, and one text appears 117 times. I first
wanted to keep only the earliest copy of each. Claude's check of `snopes.jsonl` on 2026-12-30
changed my mind:

- **Dropping repeats would skew the sample.** 584 of the 813 are nothing but a link. Counting each
  text once would cut link-only comments from 8.6% of the snopes (874 of 10,120) to 4.2% (404 of
  9,506).
- **Most copies answer different targets.** In 189 of the 199 repeated texts, every copy replies to
  a different target. A pair is a snope plus its target, so the same text can get a different label
  each time.
- **Few repeats should land in the sample.** There is a 45% chance that some text appears twice or
  more in the 100, but the average is about 0.7 extra copies (simulated).

**Alternatives considered:**

1. *Count each text once, keeping the earliest copy.* Rejected for the reasons above.
2. *Count a text once per author.* This leaves 9,775 snopes, and link-only comments fall to 6.9%.
   Rejected: it still skews the sample, by less.

**Consequences:**

- The codebook's rule on repeats stands as written.
- I write down in `docs/pilot/results.md` how many repeated texts land in the sample. A text I have
  already read may be faster to label, which matters for the time per item in criterion 2.
- **Not decided:** how repeats are handled in the Stage 2 data set.

## 2026-12-31 — DECIDED: Kill criterion 3 uses a relabel of all 100 Pilot pairs, not 30; amends the 2026-12-18 entry

*Drafted by Claude from my messages in the 2026-12-31 session. **Review status: Reviewed by me 2026-12-31.***

**Decision:** I relabel all 100 Pilot pairs, not 30 of them. Criterion 3 now reads:

At least three days after my last first-pass labeling sitting, I relabel all 100 Pilot pairs, shown
in a new order shuffled with a fixed seed, without seeing my first labels. My **self-agreement** is
κ between my two passes. The zero-shot model's agreement is κ between its labels and my first-pass
labels on the same 100. **The criterion is met if the model's κ is at least my self-agreement κ
minus 0.10.**

The 0.10 margin, and what happens if the criterion is met, are unchanged from 2026-12-18.

**When this was decided:** 41 of the 100 first-pass labels were done. No pair had been relabeled and
no model had been run, so the test is still set before either number in it exists.

**Why:**

- **Thirty items is noisier than the 2026-12-18 entry said.** It said κ on 30 items moves by about
  0.10 by chance. Claude simulated it on 2026-12-31, assuming a true self-agreement of 0.75 and six
  categories of uneven size. The exact figures depend on those assumptions.

| | 30 items | 100 items |
|---|---|---|
| Range holding 95% of measured self-agreement κ | 0.55–0.91 | 0.64–0.84 |
| Model truly 0.25 below me, but the criterion is met by chance | 13% | 1% |
| Model truly as good as me, but the criterion is not met by chance | 15% | 3% |

- **Thirty items hold too few of the rare categories.** The first 41 labels include 4
  Target-induced and 2 Off-target. A draw of 30 at that rate has about 3 and 1 or 2, too few to show
  which codebook rules I apply inconsistently.
- **The cost is about an extra hour.** At my median pace so far (64 seconds per item, 44 after item
  25), 100 items take about 75–105 minutes and 30 take about 22–32.

**Alternatives considered:**

1. *Keep 30.* Rejected for the reasons above. The 2026-12-18 entry chose it to save time.
2. *Relabel 50.* Rejected: in the same simulation, a model truly 0.25 below me still meets the
   criterion 6% of the time, and one truly as good as me misses it 11% of the time.

**Consequences:**

- A model whose true gap is close to 0.10 is still about a coin flip, even with 100 items. The
  0.10 line still decides the test; the results note says how close the result was.
- Self-agreement is not agreement between two people. I may remember some pairs, which would raise
  it. It does not replace the second labeler in Stage 3.
- The separate "model κ on all 100" number goes away, because both κ values now use all 100.
- `docs/plans/week-03-r1-pilot.md` (Blocks 5 and 6, and the Block 7 table), `docs/START-HERE.md`
  and the summary table in `docs/pilot/results.md` are updated to match.
