# Audit: X Community Notes public dataset

**Date:** 2026-07-26, revised 2026-07-27
**Status:** Documentary half complete and independently cross-checked. Instrument verified against schema-faithful fixtures (§10). Measured half still pending — requires running `scripts/audit_community_notes.py` on your machine; the sandbox this revision ran in is network-blocked from `ton.twimg.com`.
**Purpose:** Settle whether the free Community Notes dataset can carry the study's dependent variable, and at what cost.

This is an audit, not a decision. Nothing here is logged in `docs/decisions-log.md`. The
entries this audit implies are listed at the end for James to write or reject.

---

## 1. What this audit was commissioned to answer

Raised in the 2026-07-26 session after Reddit closed. Four questions:

1. Does the free dataset contain **tweet IDs**? (Determines whether hydrating noted posts via the paid API is even possible.)
2. Does it contain the timestamp of when a note **became publicly visible**, as distinct from when it was written? (Hard rule 6 — the before/after design lives or dies on this.)
3. Is there enough **volume** for the design?
4. Do the same claims get **noted repeatedly** across different posts, such that repeat-noting is a usable proxy for continued circulation?

Questions 1–3 are answered below from the official schema and published analyses.
Question 4 is not answerable from documentation and is the measured half.

---

## 2. Access and legal standing

The dataset is published by X at `x.com/i/communitynotes/download-data`, with the
files served from `ton.twimg.com/birdwatch-public-data/YYYY/MM/DD/<table>/<table>-NNNNN.zip`.

**Verified 2026-07-26:** `.../2026/07/25/notes/notes-00000.zip` and `notes-00001.zip`
both return HTTP 200, `Content-Type: application/zip`, unauthenticated. No login,
no API key, no rate limit. X's own documentation states the data is released "so
that anyone has free access to analyze the data."

Against hard rule 3 (no ToS-violating collection, no source prohibiting research use):
**clean.** This is a first-party bulk release explicitly intended for analysis. It is
categorically unlike scraping. Note that this says nothing about the X *API*, whose
developer terms are a separate instrument and govern separately.

---

## 3. The dataset is a snapshot, not an archive

This is the finding with the shortest fuse and it did not come up in the prior session.

X's documentation, verbatim: *"When notes and ratings are deleted, they will no longer
be released in any future versions of the data downloads, although the Note Status
History dataset will continue to contain metadata about all scored notes even after
they've been deleted... however, all the content of the note itself e.g. the note's
text will no longer be available."*

Consequences:

- The file published today is **not** a superset of the file published last month. Note text disappears permanently on deletion and is not recoverable from any later snapshot.
- Snapshots are cumulative but only through **48 hours before release**.
- There is no official historical archive. Third-party mirrors exist (e.g. Birdwatch Archive, `shiruken/birdwatch-data`) precisely because of this gap.
- A daily snapshot is released "on a best-effort basis" with no uptime guarantee.

**Therefore: begin snapshotting immediately, before any pipeline work.** Every day not
snapshotted is note text that may already be unrecoverable. This is cheap — a cron job
and roughly 1.3 GB per snapshot for the two tables that matter — and it is the one
action on this project that is strictly irreversible if skipped. It is also independent
of whether the X leg is ultimately chosen; the cost of snapshotting and not using it is
disk space.

Corollary worth noting for the paper: a longitudinal record of Community Notes
*including deleted notes* does not publicly exist in convenient form. Building one as a
byproduct is a modest contribution in its own right.

---

## 4. Schema findings

Source: `github.com/twitter/communitynotes`, `documentation/under-the-hood/download-data.md`,
read 2026-07-26. Five tables: Notes, Ratings, NoteStatusHistory, UserEnrollment, NoteRequests.
Joinable on `noteId`.

### 4.1 Tweet IDs — present. Question 1 answered YES.

| Table | Field | Meaning |
|---|---|---|
| Notes | `tweetId` (Long) | The post the note is about |
| Ratings | `ratedOnTweetId` (Long) | Post the note was rated on — may differ from the above for media notes |
| NoteRequests | `tweetId` (Long) | Posts where a note was *requested*, whether or not one was written |

So the hydrate-by-ID plan is viable in principle. `NoteRequests` is a bonus the prior
session didn't have: a free list of posts the community flagged as needing context,
including posts that never received a note. Potential control pool.

### 4.2 The intervention timestamp — present, and easy to get wrong. Question 2 answered YES, with a warning.

**`notes.createdAtMillis` is when the note was *written*. It is NOT when the note became
publicly visible. Using it as the fact-check date is the single most likely way to
silently invalidate this study.**

The gap is not small. DDIA measured the mean submission-to-publication lag at **100+
days in 2022, falling to ~14 days in early 2025**. Treating write-time as
intervention-time would misdate every observation by roughly two weeks in recent data
and over three months in older data — and it would misdate them *differentially*, since
the lag shrank over the study period. That is a time-varying measurement error
correlated with the running variable. It would produce confident, wrong results.

The correct fields live in **NoteStatusHistory**:

| Field | Use |
|---|---|
| `firstNonNMRStatus` | `""` / `CURRENTLY_RATED_HELPFUL` / `CURRENTLY_RATED_NOT_HELPFUL` |
| `timestampMillisOfFirstNonNMRStatus` | When it first left "Needs More Ratings" |
| `latestNonNMRStatus` | Most recent non-NMR status |
| `timestampMillisOfLatestNonNMRStatus` | When that happened |
| `currentStatus` | Status as of this snapshot |
| `timestampMillisOfMostRecentStatusChange` | Last change; `-1` if never changed |
| `lockedStatus` / `timestampMillisOfStatusLock` | Status frozen permanently, and when |

**The intervention timestamp is `timestampMillisOfFirstNonNMRStatus`, conditional on
`firstNonNMRStatus == "CURRENTLY_RATED_HELPFUL"`.** Only CRH notes are displayed to the
public. NMR and CRNH notes are not shown, so they are not interventions.

### 4.3 The intervention is an interval, not an event

Because notes can change status after publication — `latestNonNMRStatus` can differ
from `firstNonNMRStatus` — a note may be shown, then withdrawn, then shown again. The
treatment is therefore an on/off exposure window, not a step function.

This matters for how the before/after is specified. Three tiers, cleanest first:

1. **`lockedStatus == "CURRENTLY_RATED_HELPFUL"`** — status frozen, permanently displayed. Unambiguous treatment onset at `timestampMillisOfFirstNonNMRStatus`. Use these for the primary specification.
2. **Currently CRH but unlocked** — displayed now, could flip. Usable with a censoring note.
3. **Flipped in and out** — genuinely interval-valued. Either drop with a documented rule or model as time-varying treatment. Do not quietly lump these with tier 1.

`timestampMillisOfRetroLock` flags a one-time retroactive locking event on 2023-01-20;
those locks are an artifact of that event, not of the note's own trajectory. Exclude or
handle explicitly.

The share of notes in each tier is a measured quantity — the audit script reports it.

### 4.4 What the dataset does not contain

No tweet text. No engagement metrics. No tweet author. No language tag. No geography.
No topic labels. No contributor demographics.

**Implication for the matcher, which is more serious than it first sounds.** On the X
leg, the only text the free dataset gives you is `notes.summary` — the contributor's
*explanation*. That is prose written to rebut a claim, not prose asserting it. The spec's
extraction step (spaCy v1) was designed to pull claims out of posts that make them.
Pulling the target claim out of a rebuttal is a different problem with inverted polarity:
"This is false; the CDC never said X" contains claim X only as a mention, not an
assertion. A naive extractor will happily produce the *rebuttal* as the claim.

This does not sink the approach, but it means the X leg needs an extraction step
validated separately against note text, and the ≥90% precision gate (hard rule 1) must be
met on that distribution — not inherited from a gate met on post text. Budget for this;
it is not free.

### 4.5 `isMediaNote` — a free signal for the repeat-circulation construct

`notes.isMediaNote == 1` means the note is attached to an *image*, and X applies it to
every post containing that image. X is telling you, at no cost, that this piece of
content recirculated across multiple posts.

That is a partial ground truth for exactly the construct question 4 is trying to measure,
and it is worth checking before building anything semantic. If media notes are a decent
share of the corpus, they are the cheapest possible pilot for "does the same content
resurface, and does noting it change that."

### 4.6 Two schema volatility warnings

X changes columns without version bumps. The changelog shows additions on 2026-05-28
(`suggestionId`), 2026-02-04 (`isCollaborativeNote`, `suggestion`), 2025-09-30
(`ratingSourceBucketed`). There is a live issue in X's own repo (#396) about
`notes-00000.tsv` gaining a 24th column and breaking their parser.

Parse by header name, never by position, and record the observed header of every snapshot
alongside it. Otherwise a silent column insertion corrupts the archive you are building
in §3.

Second: `isCollaborativeNote` and the AI Note Writer program (`enrollmentState ==
"apiEarnedIn"`) mean a growing share of notes are machine-authored — an R Street analysis
put AI output at 12.7% of one month's notes as of March 2026. If notes are your
fact-check source, a rising fraction of your "fact-checks" are LLM-generated. That is a
framing problem, not a fatal one, but under hard rule 5 it has to be stated, not
discovered by a reviewer.

---

## 5. Volume and feasibility

From DDIA's full-dataset analysis (Jan 2021 – Mar 2025 snapshot):

| Table | Size | Rows |
|---|---|---|
| Notes | 917 MB | 1,764,939 |
| NoteStatusHistory | 404 MB | one row per scored note |
| Ratings | 81.45 GB | 276,000,000+ |
| UserEnrollment | 134 MB | — |

**You need Notes + NoteStatusHistory. That is ~1.3 GB.** DDIA's claim that the dataset
requires BigQuery is true for their rating-level analysis and false for yours. This runs
on a laptop in pandas, or SQLite if you want it in `research.db`. Do not download Ratings.

Publication rates, DDIA:

- English: 1.12M notes submitted, **82,800 published (7.1%)**
- Spanish: 165k submitted, 7,800 published (4.7%)
- English publication rate **fell** from 9.5% (2023) to 4.9% (early 2025)
- 17%+ of English notes were never rated at all by Q1 2025

**Question 3 answered YES, with the caveat that your universe is ~83k English published
notes over four years — roughly 1,700/month — not 1.76M.** That is ample for claim
matching and comfortably ample for the 300+ hand-labeled evaluation set. It is not so
large that any subset is automatically representative.

The falling publication rate is itself a threat to a pooled before/after design: the bar
for treatment rose over the study period, so "notes published in 2021" and "notes
published in 2025" are not the same treatment. Time fixed effects at minimum.

---

## 6. The design this actually unlocks

The prior session concluded that no true "before" window is purchasable, because
archive search is Enterprise-only and by the time you see a note the claim has already
circulated. **That conclusion is wrong, and the schema is why.**

The publication lag is the loophole. Sequence:

1. A note is written on day 0.
2. It appears in the free daily snapshot on day 2 (48-hour lag). **You now know about it.**
3. It becomes publicly visible a median ~14 days later — if it ever does. **The intervention has not happened yet.**

Between steps 2 and 3 you have roughly a twelve-day window in which you know which post
is about to be treated and the treatment has not landed. Polling that post's
`public_metrics` during that window is a genuine pre-treatment baseline, collected
prospectively, at $0.005 per read, with **zero spend on search**.

The design that follows:

- **Free, daily:** snapshot Notes + NoteStatusHistory. Detect new notes; detect status transitions to CRH.
- **Paid, per post:** poll `GET /2/tweets?ids=` for `public_metrics` on posts with a live candidate note. Dense around the expected transition, sparse in the tail.
- **Treatment onset:** `timestampMillisOfFirstNonNMRStatus` where `firstNonNMRStatus == CRH`, cross-checked against your own snapshot diffs — you will observe the transition independently, which is a free validity check on X's own field.
- **Control group:** posts whose note was written but **never published**. >90% of notes. Same selection mechanism — a contributor judged the post misleading — differing only in whether the note went public.

That control group is the strongest part of this and it is free. It is not random
assignment; notes that publish differ systematically from notes that don't, and that
difference is confounded with claim characteristics. But it is a far better comparison
than noted-vs-unnoted posts, and the confound is characterizable rather than invisible.

Rough cost per tracked post: ~14 daily pre-reads + ~14 daily post-reads + ~8 weekly tail
reads ≈ 36 reads ≈ **$0.18**. A $100 budget buys ~550 tracked posts, or more if controls
are polled sparsely. Deduplication is per 24h UTC, so intra-day re-fetches are free;
batching 100 IDs per request saves rate limit, not money.

**What this design cannot do:** it measures engagement on the *noted post*, not
circulation of the *claim* across a community. It is a post-level panel, not a
community-comparative corpus study. It answers "do notes suppress engagement, and
differentially by claim valence" — a real and publishable question, sitting in an active
literature — but it is **not the question in the spec**. Adopting it is a change of
research question and needs its own decisions-log entry, not a quiet substitution.

---

## 7. Open — the measured half

Not answerable from documentation. `scripts/audit_community_notes.py` computes these.

1. **Repeat-noting rate (question 4).** Do distinct posts receive notes about the same claim over time, and how often? Requires clustering note summaries. The script ships a cheap lexical proxy (near-duplicate detection over `summary`) as a floor estimate — real numbers need the sentence-transformer stage. If the lexical floor is already substantial, the semantic rate is higher and the construct is live. If the lexical floor is near zero, that is weak evidence against, not proof.
2. **Media notes.** Share of notes with `isMediaNote == 1`, and the distribution of posts per media note. Direct, X-labeled evidence of content recirculation.
3. **Status tier shares.** What fraction of published notes are locked-CRH (clean), currently-CRH-unlocked, or flipped. Determines the usable sample for the primary specification.
4. **Current publication lag. — HIGHEST PRIORITY.** Median days from `createdAtMillis` to `timestampMillisOfFirstNonNMRStatus` for CRH notes, by year. Two published sources disagree by 13x on this (§9.1) and §6's design exists only if the larger figure is right. Read the `share >= 3d` column first: it is the fraction of published notes for which a prospective baseline is possible at all, after the 48-hour snapshot lag. If that share is small in 2025–2026, §6 is dead and the audit's recommendation changes.
5. **Current volume.** Notes and published notes per month through July 2026. DDIA stops at March 2025.
6. **Posts with multiple notes.** Count of distinct `noteId` per `tweetId` — different from question 1, and a free lower bound on contested content.

---

## 8. Verdict

- **Q1, tweet IDs:** Yes. Confirmed in schema.
- **Q2, publication timestamp:** Yes, in NoteStatusHistory. `notes.createdAtMillis` is a trap; the correct field is `timestampMillisOfFirstNonNMRStatus` gated on `firstNonNMRStatus == CRH`.
- **Q3, volume:** Yes. ~83k published English notes over four years; the two needed tables total ~1.3 GB.
- **Q4, repeat-noting:** Unresolved. Requires the script.

Added 2026-07-27: the volume figures are corroborated by an independent source (§9), the
instrument has been verified and two defects fixed (§10), and **§6's design is now
explicitly conditional on a publication-lag number that two published sources disagree
about by a factor of thirteen** (§9.1).

The dataset is richer than the prior session assumed on timestamps and poorer than
assumed on text. The publication lag turns out to be an asset rather than a defect,
and it is what makes a prospective pre/post design affordable. The binding constraint
is no longer money or access — it is that the question changes shape, from
community-comparative circulation to post-level engagement response.

**Immediate action regardless of what is decided: start the daily snapshot.** §3 is the
only irreversible item on this page.

---

## 9. Cross-check against an independent source (added 2026-07-27)

§5 rests entirely on DDIA. A second full-dataset source — Bulovic & Yasseri's
four-year resource paper, covering 2021-01-23 to 2025-01-23 — was checked against it.

| Quantity | DDIA (to 2025-03) | Bulovic & Yasseri (to 2025-01) |
|---|---|---|
| Notes | 1,764,939 | 1,614,743 |
| Distinct noted posts | — | 1,016,673 |
| Contributors | — | 227,702 |
| Published share | 7.1% (English) | 8.3% (all languages) |
| Posts with ≥1 note that ever got a published note | — | 13.55% |

The two agree within what the different cutoffs and denominators explain. §5's volume
conclusion survives. Two things the second source adds:

- **Mean 1.59 notes per noted post**, max 90 on a single post. This is a free prior for
  Q6 — if the script returns wildly different, suspect the run, not the finding.
- **13.55% of noted posts ever carry a published note.** The control pool in §6 (noted
  but never published) is therefore ~86% of noted posts. Large, and free.

### 9.1 A conflict that §6 depends on — unresolved

**DDIA puts the submission-to-publication lag at ~14 days in early 2025. Bulovic &
Yasseri report an average delay of 26 hours before a helpful note appears.** These
differ by a factor of roughly thirteen, and §6's entire design lives inside that gap.

The likely explanation is that they measure different intervals — 26 hours is plausibly
post-creation-to-note-display, or eligibility-to-display, rather than
note-written-to-first-CRH. But that is a guess and this audit does not resolve it.

Why it matters, stated plainly: §6 claims a ~12-day window in which a note is visible in
the free snapshot but not yet visible on X, and calls that window a free pre-treatment
baseline. Snapshots trail by 48 hours. **If the true median lag is 26 hours, the note has
already published before it ever reaches the snapshot, the window is negative, and §6's
design does not exist.** The prospective-baseline argument is the single strongest claim
in this audit and it is currently resting on the larger of two conflicting numbers.

Q4 of the script measures this directly from `timestampMillisOfFirstNonNMRStatus` minus
`createdAtMillis`, which is unambiguously the right interval. **Treat §6 as conditional
until that number is in hand.** It is the highest-value line in the whole run.

---

## 10. Instrument verification (added 2026-07-27)

The script was executed against synthetic fixtures reproducing the documented column
sets of Notes (24 cols) and NoteStatusHistory (23 cols), with 4,000 notes over 3,200
posts, planted exact and near-duplicate summaries, all four status trajectories,
retro-locks, and media notes. Two defects were found and fixed.

### 10.1 Silent 19-digit ID corruption — severe

`pd.read_csv` inferred `int64` for `noteId` and `tweetId` on clean input. **A single
blank or malformed cell anywhere in the file promotes the column to `float64`, which
holds ~15 significant digits — and these IDs are 19.** Distinct IDs then collapse onto
shared values with no error and no warning.

Measured on the fixture: one blank `tweetId` cut the distinct-post count from **3,200 to
1,213**. Every downstream count is wrong, and wrong in the direction that *inflates*
apparent repeat-noting — the exact number this audit exists to produce. A corrupted run
is indistinguishable from a clean one by eye.

Fixed by reading all ID columns as strings, with a round-trip assertion over every raw
ID in the fixture. Note the general lesson for the pipeline: **X's IDs must never touch
a float, in this script, in the ingestion client, or in the `research.db` schema.**

### 10.2 Schema drift aborted the run

Removing one NoteStatusHistory column raised `KeyError` and killed the run — the exact
failure §4.6 warns about. Now reports a `Schema drift` banner and degrades the affected
sections instead. A partial answer beats no answer when the snapshot is a moving target.

### 10.3 Two measurement changes

- **The near-duplicate pass silently skipped buckets over 300 rows** to bound an O(n²)
  comparison. Those are the *largest* repeated-phrasing groups, so the reported floor was
  a floor under a floor. The skipped share is now reported.
- **Q1 now measures over all notes as well as published notes.** The construct is whether
  a claim keeps resurfacing; an unpublished note is still evidence that it did. On the
  fixture the two populations differed 5x in post coverage. If they diverge sharply on
  real data, that divergence is a finding in itself — it would mean recurring claims are
  systematically harder or easier to get published, which bears directly on the
  partisan-asymmetry literature.

### 10.4 The error channel conflated three different failures (found on first real run)

The first attempt on James's machine died with
`CERTIFICATE_VERIFY_FAILED ... unable to get local issuer certificate`, reported by the
script as **"No files found for notes at 2026/07/25. Try an earlier date."** The advice
was wrong and pointed at the data instead of the machine.

Cause: `_get()` caught every exception and returned `None`, and `None` means "this part
does not exist." A TLS failure, a timeout, a 500, and a genuinely absent file were
therefore indistinguishable. Three fixes:

- **`_get()` returns `None` only for 403/404.** Everything else raises `FetchError` with
  the actual cause. TLS verification failures carry the remedy in the message.
- **A verifying SSL context that prefers `certifi`.** Python installed from python.org
  ships its own OpenSSL and never reads the macOS keychain, so HTTPS fails until its
  `Install Certificates.command` is run. `certifi` is already present via `requests`.
  Verification stays **on** in both paths — disabling it to make a download succeed would
  be an unlogged decision to trust an unauthenticated source, on a project whose entire
  claim is auditability.
- **Automatic date walk-back**, default 7 days. X publishes "on a best-effort basis," so
  an absent date is normal operation. A `FetchError` is different in kind and aborts
  immediately rather than being retried away — otherwise a certificate problem would
  present as seven missing snapshots.

Verified by stubbing the network: TLS error raises with guidance, 404 returns `None`, 500
raises, walk-back steps to the fourth day and completes, and a TLS error makes exactly one
attempt. The general lesson, which applies to the ingestion client too: **a probe that
treats every failure as "absent" will eventually tell you the data is missing when the
truth is that your machine is misconfigured.**

### 10.5 Not verified

Fixtures test parsing and arithmetic, not X's actual data. Still unexercised: real part
counts and file splitting, the download path, real tab-escaping in `summary`, and any
column X has changed since the docs were last written. The first real run should be
treated as a smoke test, and `manifest.json` headers compared against §4's schema before
any number is believed.

---

## 11. Decisions-log entries this implies

To be written by James, or rejected. Not written by this audit.

1. `PENDING` — X Community Notes as the fact-check source for the replacement platform leg. Not decided.
2. `PENDING` — whether to change the research question from community-comparative claim circulation to post-level engagement response. §6 makes the second affordable and the first still unavailable on X. Not decided.
3. A decision entry, if taken: **begin daily snapshotting of the Community Notes public data**, on the §3 rationale, independent of (1) and (2). This one is cheap, reversible in cost and irreversible in omission, and does not commit the project to X.
4. If the X leg is adopted: an entry fixing `timestampMillisOfFirstNonNMRStatus` gated on `firstNonNMRStatus == CRH` as the operational fact-check date, with §4.2 as rationale. This is exactly the editorial choice hard rule 2 exists for.

---

## Sources

- [Downloading data — Community Notes Guide](https://github.com/twitter/communitynotes/blob/main/documentation/under-the-hood/download-data.md) — full schema for all five tables; re-read and re-verified 2026-07-27
- [Bulovic & Yasseri, *From Birdwatch to Community Notes*](https://arxiv.org/html/2510.09585v2) — independent four-year full-dataset analysis: 1,614,743 notes, 1,016,673 posts, 8.3% published, 13.55% of noted posts, 26-hour delay figure (§9)
- [Community Notes API introduction — X Developer docs](https://docs.x.com/x-api/community-notes/introduction) — AI Note Writer endpoints, rate limits
- [A Deep Dive into X's Community Notes (DDIA, July 2025)](https://ddia.org/en/a-deep-dive-into-xs-community-notes-report) — table sizes, 1,764,939 notes, publication rates, 14-day lag
- [AI Writers on Community Notes (R Street Institute)](https://www.rstreet.org/research/ai-writers-on-community-notes-an-evaluation-of-seven-months-of-data/) — AI-authored note share
- [X API pricing](https://docs.x.com/x-api/getting-started/pricing) — $0.005/post read, 24h dedup
- [twitter/communitynotes issue #396](https://github.com/twitter/communitynotes/issues/396) — undocumented column addition breaking parsers
