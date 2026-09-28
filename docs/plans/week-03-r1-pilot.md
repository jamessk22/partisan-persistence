> **DRAFT — pending confirmation.** Generated 2026-09-27 by weekly-plan-builder.
> Confirm before working from it: (1) the **12.5-hour** size, against a school-term week that also
> holds the October 1 proposal; (2) the **block order**, which puts the reading second so the
> cheapest kill test runs early; (3) the file name, **week-03**, which counts plans rather than
> calendar weeks since July.

# Week 3 — R1: the de-risking pilot

**Plan window:** Sun September 27 → Sun October 4, 2026
**Size:** 12.5 h of work. No budget is set yet for a school-term week (see confirmation item 1).
**Covers:** roadmap item **R1** in full. R1 is ~5 h in the roadmap, plus ~3 h of reading that
`direction.md` puts before it, times the 1.5–2× first-time multiplier recorded for this project.
**Governing entries:** decisions log 2026-09-27 (Arctic Shift approved; direction adopted with R1
kill criteria; instrument-primary; PENDING on usernames in raw files)
**Predecessor:** `../archive/plans/week-02-x-leg-foundation.md` (SEALED 2026-09-25)

---

## Carryover summary

**Nothing carried forward.** Week 2's Blocks B–I belonged to the X leg. The 2026-09-25 audit sealed
that plan without carrying them, and the 2026-09-27 direction entry makes X the named fallback, so
none of that work is in the queue.

**What the decisions log changed in the queue:**

- **Added:** R1, now the active work item (2026-09-27, direction adopted).
- **Added:** the four kill criteria, which R1 exists to test. Block 7 records the verdict.
- **Added:** resolving the username PENDING (2026-09-27). It blocks backups of the raw files, not
  R1 itself.
- **Added:** re-pulling 2016-12-31, which appears to be missing from the posts file (2026-09-27
  Arctic Shift entry, consequence (a)).

---

## How to use this plan

- **Blocks run in order.** Each one's output is the next one's input, except Block 2 (reading),
  which can be done any time before Block 7.
- **The code is yours.** This plan gives function signatures, file paths, and definitions of
  done. It does not give implementations. Ask for review once something runs.
- **Stop early on criterion 4.** If Block 2 finds that either paper already classifies
  fact-check-citation function at scale, stop R1, write the reopening entry (Block 7.3), and
  re-plan. There is no point in labeling 100 items for a direction that has to be reshaped.
- **Anything that leaves `data/` contains no usernames.** Every interim file, labeling CSV, and
  results note is built without `author` fields. That is true under all three options in the
  PENDING entry, so none of R1 waits on it.
- **The hours are estimates for a first attempt.** If a block takes twice as long, that is
  information for R2's estimate, not a problem.

---

## Time budget summary

| Block | Work | Hours |
|---|---|---|
| 1 | Finish and verify the pull; re-pull 2016-12-31; manifest; username decision | 1.5 |
| 2 | Read pgad018, "Why They Link", and Parekh's codebook section (kill criterion 4) | 3.0 |
| 3 | Snope extraction and replication count (criterion 1, first half) | 2.0 |
| 4 | Target reconstruction and the ~100-pair sample (criterion 1, second half) | 1.5 |
| 5 | Label ~100 pairs, timed (criterion 2) | 2.0 |
| 6 | Zero-shot LLM on the same items, κ (criterion 3) | 1.5 |
| 7 | Verdict, results note, log entry | 1.0 |
| | **Total** | **12.5** |
| | Carryover | 0.0 |
| | New work | 12.5 |

**If the week is shorter than 12.5 h**, cut from the end: finishing through Block 4 leaves a clean
stopping point, with the corpus verified and the pairs ready to label. Do not cut Block 2 to make
room. It is the cheapest kill test.

**Suggested rhythm.** Block 5 goes in 30–45 minute sittings (fatigue lowers label quality, per
`direction.md`), so it spreads naturally across two or three evenings. Blocks 3–4 are best done in
one longer sitting, because the second pass over the comments file depends on the first.

---

## Week-level exit criteria

- [ ] Both raw files verified, 2016-12-31 present, a manifest written, and the files in a dated
      folder
- [ ] The username PENDING resolved by a DECIDED entry, or still PENDING with the backup held
      explicitly
- [ ] One notes file per paper in `docs/prior-work/`, each ending in a one-line verdict on
      criterion 4
- [ ] Snope count for r/politics Sept–Dec 2016 compared against Parekh's r/politics figure
- [ ] Target-recoverability rate for all snopes and for the sample
- [ ] ~100 labeled pairs with a time for each item
- [ ] Zero-shot κ against my labels, with the model, date, and prompt recorded
- [ ] `docs/r1/results.md` with all four criteria marked met or not met
- [ ] A dated log entry: the direction stands, or it is reopened

---

## Block 1 — Finish and verify the pull (1.5 h)

**1.1 Let the comments download finish, then verify both files (0.25 h).**
- Every line parses as JSON. Report the line number of any that does not; a truncated last line
  is the usual sign of an interrupted download.
- Record count, plus min and max `created_utc` as UTC datetimes, for each file.
- Confirm `created_utc` is the field you filter on everywhere (hard rule 6). Some Arctic Shift
  records also carry `retrieved_on` or edit times. Those are the wrong column.
- Delete the `.crswap` file only once the browser reports the download complete.

**1.2 Re-pull 2016-12-31 for posts and comments (0.25 h).**
- Request 2016-12-31 00:00:00 → 2017-01-01 00:00:00 UTC, as separate files.
- Check for duplicate `id`s against the main files before combining. Keep separate files and
  read both if combining is messy.

**1.3 Dated folder and manifest (0.5 h).**
- Move the files to `data/raw/arctic_shift/r_politics/2016-09-01_2016-12-31/` (use `mv -n`).
- Write `MANIFEST.md` in that folder: source (Arctic Shift, which tool or endpoint), the requested
  range, the download date, record counts, SHA-256 of each file, and the 1.2 fix. No usernames.
- The manifest is what the paper's provenance section cites. It is worth the half hour.

**1.4 Resolve the username PENDING (0.5 h).** Read the 2026-09-27 PENDING entry, choose, and write
the DECIDED entry. The raw files do not get backed up until this is done. This is your decision;
the entry already lists the three options.

**Done when:** the manifest exists with checksums and the date range confirmed to end on
2016-12-31, and the log has either a DECIDED entry on usernames or an explicit hold.

| Failure mode | What it looks like | Response |
|---|---|---|
| Truncated final line | JSON error on the last line only | Re-download that file. Do not trim the line and move on |
| Timezone drift | Counts near the window edges look off | Filter only on `created_utc`, in UTC |
| Duplicate ids after the re-pull | Same `id` in both files | De-duplicate on `id` when reading, and note it in the manifest |

---

## Block 2 — Read the three sources (3.0 h)

**2.1 Get the papers (0.25 h).** PNAS Nexus 2(3): pgad018 (2023), arXiv:2601.17601, and Parekh,
Margolin & Ruths (2020), DOI 10.1145/3394231.3397904. Save them to
`docs/prior-work/sources/` (create the folder; check whether you want PDFs in git).

**2.2 pgad018 and "Why They Link" (2.0 h).** Answer the same questions for each, in
`docs/prior-work/pgad018.md` and `docs/prior-work/why-they-link.md`:
1. Data: platform, window, and how they found the links
2. Do they classify the *function* of a fact-check citation within a conversation, or only its
   presence, spread, or general hyperlink intent?
3. Their categories, and whether any map onto Parekh's six
4. Manual or automated? If automated, which model and what reported performance?
5. What would part (a) have to do differently to still be new?

End each file with one line: **Criterion 4: met / not met**, and a sentence why.

**2.3 Parekh's codebook (0.75 h).** From the paper, write `docs/r1/codebook.md` in your own words:
the six categories, the cascade order (which label wins when two apply), the exact definition of
a snope and of its target, and whether top-level link posts count. Also note **which of the three
counts (8,084 / 1,044 / 225) is r/politics**. `direction.md` gives the numbers but not which
community each belongs to. Blocks 3–6 all depend on this file.

**Done when:** the three notes files exist, the two paper notes each end in a verdict, and
`codebook.md` states the snope definition and the r/politics count.

| Failure mode | What it looks like | Response |
|---|---|---|
| Paywalled | Can't get pgad018 | PNAS Nexus is open access; try the journal site first |
| "Partly overlaps" | The verdict isn't clean | Criterion 4 is about *function classification at scale*. Overlap in data or topic is not a hit. Write down the overlap anyway; it shapes the related-work section |

---

## Block 3 — Snope extraction and the replication count (2.0 h)

**Suggested module layout** (reused by R2, so it lives in `src/pp/`):

```python
# src/pp/arctic.py
def iter_jsonl(path: Path) -> Iterator[dict]: ...
    # streams line by line; raises with the line number on bad JSON

# src/pp/snopes.py
FACT_CHECK_DOMAINS: tuple[str, ...] = ("snopes.com", "politifact.com")
def find_fact_check_links(text: str) -> list[str]: ...
    # returns the matched domains; handles http/https, www., m., subdomains, markdown links
def extract_snopes(comments: Path, posts: Path, start_utc: int, end_utc: int) -> Iterator[dict]: ...
    # yields id, parent_id, link_id, created_utc, body, domains — no author fields
```

**3.1 Link matcher plus tests (0.75 h).** Write `tests/test_snopes.py` first with the cases that
break naive regexes: `https://www.snopes.com/...`, `snopes.com` with no scheme, `m.snopes.com`,
a markdown link `[text](url)`, `notsnopes.com` (must not match), and the URL inside a quoted
parent (`> ...`), which decide per `codebook.md` whether it counts.

**3.2 Extract (0.5 h).** Stream the comments, and posts if the codebook counts them. Write
`data/interim/r1/snopes.jsonl`.

**3.3 Replication count (0.75 h).** Count snopes by domain and compare against Parekh's r/politics
figure. Put the numbers in `docs/r1/results.md` under criterion 1. A gap under 20% passes.
Whatever the size, write down likely causes: deleted comments since 2016, their dedup rules,
link shorteners, and whether they counted comments, links, or pairs.

**Done when:** the tests pass, `snopes.jsonl` exists, and the results note has the count, Parekh's
count, and the percent difference.

| Failure mode | What it looks like | Response |
|---|---|---|
| Memory | Loading the whole comments file into pandas stalls | Stream it. That is the practice R2 needs anyway |
| Count far too high | 2–3× Parekh | Check whether you're counting links rather than comments, or matching quoted text |
| Count far too low | Under half | Check scheme-less links, `m.` subdomains, and whether the Dec 31 pull made it in |

---

## Block 4 — Target reconstruction and the ~100-pair sample (1.5 h)

```python
def resolve_targets(snopes: list[dict], comments: Path, posts: Path) -> dict[str, dict | None]: ...
    # parent_id "t1_" → comment, "t3_" → post; second streaming pass, looking up only needed ids
def is_recoverable(target: dict | None) -> bool: ...
    # present, and body/selftext not "[deleted]" or "[removed]"
def sample_pairs(pairs: list[dict], n: int = 100, seed: int = 20260927) -> list[dict]: ...
```

**4.1 Resolve targets (0.75 h).** Two passes: collect the parent ids you need, then stream once to
fetch only those. Snopes in early September whose parent predates 2016-09-01 get counted
separately as boundary cases, not as unrecoverable.

**4.2 Recoverability (0.25 h).** Report the rate over all snopes and over the sample. Criterion 1's
second half needs at least 80% in the sample.

**4.3 Sample and write the labeling file (0.5 h).** Sample 100 pairs with a fixed seed. Write
`data/labels/r1_pilot.csv` with columns `pair_id, target_text, snope_text, label, seconds,
notes`. No authors, and shuffled so the order doesn't follow time.

**Done when:** both recoverability rates are in the results note, and the CSV has 100 rows with
empty label columns.

| Failure mode | What it looks like | Response |
|---|---|---|
| Link-post targets have no text | A `t3_` parent is a bare link | Use the title plus URL as target text; note it in `codebook.md` |
| Sample dominated by one thread | Many pairs share a `link_id` | Note it. Stratifying is R2's job, not R1's |

---

## Block 5 — Label the pairs, timed (2.0 h)

**5.1 A small labeling script (0.5 h).** `scripts/r1_label.py`: shows target and snope, takes a
1–6 key, writes the label and the seconds taken to the CSV, and resumes where it stopped. Per-item
timing is what criterion 2 needs. Batch timing can't give a median.

**5.2 Label in 30–45 minute sittings (1.5 h).** Have `codebook.md` open. Put a short note on any
item you hesitate over; those notes are the start of part (b).

**5.3 Back up the labels file after each sitting.** Your labels can't be regenerated, and the file
has no usernames, so the username PENDING doesn't hold this up (hard rule 7).

**Done when:** 100 labels, a time for each, and in the results note: the median seconds after item
25, and the label distribution next to Parekh's r/politics mix.

| Failure mode | What it looks like | Response |
|---|---|---|
| Slow start | The first 25 take 3+ minutes each | Expected. Criterion 2 measures after item 25 |
| Everything goes to Unspecified | 70%+ | Reread the cascade in `codebook.md`. Parekh had 42–48%. Note the difference; it's a finding |

---

## Block 6 — Zero-shot LLM on the same items (1.5 h)

**6.1 Choose the model and freeze the prompt before looking at the results (0.25 h).** The
prompt is the six definitions from `codebook.md` plus the cascade rule, and nothing tuned on your
labels. If you change the prompt after seeing κ, it is no longer zero-shot. Record the model name
and version, the date, the temperature (0), and a hash of the prompt in the results note.
The comment text sent to a third-party API is public and has no usernames. Note that in the
results as well.

**6.2 Run it (0.5 h).** `scripts/r1_zero_shot.py`. Store the raw responses. An unparseable
response is recorded as unparseable, not silently turned into Unspecified.

**6.3 κ and the confusion matrix (0.75 h).** Cohen's κ between the model and your labels
(`sklearn.metrics.cohen_kappa_score`, a new dependency), a confusion matrix, and per-class counts.
Criterion 3 is met if κ ≥ 0.62. On 100 single-annotator items this is a signal, so also note
which classes the model confuses. That is what R3 will fight with.

**Done when:** κ, the confusion matrix, and the model details are in the results note.

---

## Block 7 — Verdict and log entry (1.0 h)

**7.1 Fill in the results table (0.25 h)** in `docs/r1/results.md`:

| # | Kill criterion | Passes if | Result | Pass? |
|---|---|---|---|---|
| 1a | Snope count vs Parekh r/politics | within 20% | | |
| 1b | Target recoverable, sample | ≥ 80% | | |
| 2 | Median seconds per item after item 25 | ≤ 180 s | | |
| 3 | Zero-shot κ vs my labels | < 0.62 | | |
| 4 | Prior work already does it | no | | |

**7.2 What R1 says about the stack (0.25 h).** A few lines for the open stack question: what the
zero-shot errors suggest, whether the texts fit a base-size encoder's context, and anything
surprising in the data.

**7.3 The log entry (0.5 h).** Either "R1 passed, the direction stands," with the numbers, or "R1
met criterion N, reopening," with the options named in the 2026-09-27 entry. Then re-run
`weekly-plan-builder` for R2. **Don't wait for Sunday.**

**Done when:** the table is full and the entry is written.

---

## Next up (not reached this period)

The queue after R1, in order. Not scheduled.

1. **Corpus-scope decision** (~1 h): a bounded set of communities, or all of Reddit. Gates R2's
   size.
2. **Backup of the Arctic Shift raw files and the Community Notes snapshot** (~1.5 h), in the
   form the username decision allows.
3. **Author-hashing scheme entry** (~0.5 h), which is a log gap.
4. **R2: corpus reconstruction at scale** (~20 h roadmap, 30–40 h realistic).

## Held pending a decision

- **Backing up the raw Arctic Shift files:** held pending the username entry (Block 1.4).
- **R2 and everything after it:** held pending the R1 verdict (Block 7).

## Pace and projection

Last plan (Week 2, July 26 → August 2): 2.5 of 19.5 planned hours delivered. No plan was active
August–September; that time went into documentation, not a scheduled period. At this plan's size,
R1 finishes around October 4, which puts R2 at the start of the Winter Term build.

## What this week deliberately does NOT do

- **The October 1 proposal.** It is yours to write, it takes time this week, and this plan doesn't
  count those hours. The log now supports naming the direction in it, with R1 described as the
  first step.
- No collection beyond r/politics Sept–Dec 2016. Corpus scope is undecided.
- No other communities. r/The_Donald and r/hillaryclinton belong to R2.
- No fine-tuning. That's R3.
- No database schema. R1 runs on files; the schema waits for the stack decision.
