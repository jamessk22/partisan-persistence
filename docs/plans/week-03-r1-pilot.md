> **Note, 2026-11-09.** This is the detailed plan for **Stage 1 (Pilot)**, called R1 below. Status
> and the next step are in `../START-HERE.md`; the dates and the "plan window" in this file are out
> of date. Who writes the code changed (decisions log 2026-11-09): "The code is yours" now means the
> research code in Blocks 3–7, and Claude may build helper tools. The fetch plan that replaced
> Block 1 is now Stage 2 work that Claude builds. Stage 1 runs on the corpus it produced
> (decision C, log 2026-12-18).

> **DRAFT — pending confirmation.** Generated 2026-09-27 by weekly-plan-builder.
> Confirm before working from it: (1) the **12.5-hour** size, against a school-term week that also
> holds the October 1 proposal; (2) the **block order**, which puts the reading second so the
> cheapest kill test runs early; (3) the file name, **week-03**, which counts plans rather than
> calendar weeks since July.
>
> **Note, 2026-10-13.** Block 1 is replaced by `r1-arctic-fetch.md` (confirmed 2026-09-29). The
> plan window below has passed with R1 unfinished; Blocks 2–7 still apply as written, at about
> 4–5 h per week. Winter Term (Jan 5–23) is no longer a dedicated build block, only evenings;
> see the Time budget in `START-HERE.md`.
> 
> **Updated 2026-10-26** to match `r1-arctic-fetch.md`, following that plan's "Effect on
> week-03" section. Block 1 now points to the fetch plan, the size is about 22 h instead of 12.5 h,
> and Blocks 3–6 read the cleaned Parquet corpus. Where the fetch plan already specifies something
> (corpus layout, columns, hashing, provenance), this plan points to it instead of repeating it.
> Confirmation item (1) above now refers to the 22 h size.

# Week 3 — R1: the de-risking pilot

**Plan window:** Sun September 27 → Sun October 4, 2026
**Size:** about 22 h of active work, plus two unattended nights: ~11 h in `r1-arctic-fetch.md`
(which replaces Block 1's 1.5 h) and ~11 h in Blocks 2–7. At 4–5 h a week, about five weeks.
**Covers:** roadmap item **R1** in full. R1 is ~5 h in the roadmap, plus ~3 h of reading that
`direction.md` puts before it, times the 1.5–2× first-time multiplier recorded for this project.
The fetch-and-clean work added about 9.5 h on top of that.
**Governing entries:** decisions log 2026-09-27 (Arctic Shift approved; direction adopted with R1
kill criteria; instrument-primary) and the four 2026-09-29 entries (API script; author hashing;
cleaned Parquet only, which resolves the 2026-09-27 username PENDING; PENDING on usernames inside
comment text). The 2026-09-29 entries are not yet reviewed by James; fetch plan Step 0 does that.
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
- **Changed 2026-09-29:** the last two items are absorbed by `r1-arctic-fetch.md`. The
  cleaned-Parquet entry resolves the username PENDING, and the API script re-fetches all four
  months, so no separate 2016-12-31 re-pull is needed. A new PENDING, usernames inside comment
  text, takes its place (see How to use this plan).

---

## How to use this plan

- **Blocks run in order,** starting with `r1-arctic-fetch.md` in place of Block 1. Each one's
  output is the next one's input, with two exceptions: Block 2 (reading) can be done any time
  before Block 7, and fits well into the fetch plan's two download nights; Block 3.1 (the link
  matcher and its tests) can be built while the fetch work is under way.
- **The code is yours.** This plan gives function signatures, file paths, and definitions of
  done. It does not give implementations. Ask for review once something runs.
- **Stop early on criterion 4.** If Block 2 finds that either paper already classifies
  fact-check-citation function at scale, stop R1, write the reopening entry (Block 7.3), and
  re-plan. There is no point in labeling 100 items for a direction that has to be reshaped.
- **No author field leaves `data/`.** The corpus stores only `author_hash` (fetch plan, "Author
  hashing"), and every interim file, labeling CSV, and results note is built without it.
  **Comment text is a different matter:** bodies can contain `/u/name` mentions, and that text
  goes into the labeling CSV (Block 4) and to a third-party model (Block 6). That is the
  2026-09-29 PENDING. It must be settled before fetch plan Step 11, because one of its options
  changes the cleaning rules.
- **The hours are estimates for a first attempt.** If a block takes twice as long, that is
  information for R2's estimate, not a problem.

---

## Time budget summary

| Block | Work | Hours |
|---|---|---|
| 1 | **Replaced by `r1-arctic-fetch.md`**, Steps 0–12: fetch, clean, and verify the corpus; manifest. Plus two unattended nights | 11.0 |
| 2 | Read pgad018, "Why They Link", and Parekh's codebook section (kill criterion 4) | 3.0 |
| 3 | Snope extraction and replication count (criterion 1, first half) | 2.0 |
| 4 | Target reconstruction and the ~100-pair sample (criterion 1, second half) | 1.5 |
| 5 | Label ~100 pairs, timed (criterion 2), then relabel them (criterion 3) | 3.5 |
| 6 | Zero-shot LLM on the same items, κ (criterion 3) | 1.5 |
| 7 | Verdict, results note, log entry | 1.0 |
| | **Total** | **23.5** |
| | Carryover | 0.0 |
| | New work | 23.5 |

**This is no longer one week.** At 4–5 h a week it runs about five weeks: roughly two and a half
for the fetch plan, then two and a half for Blocks 2–7. If time runs short, cut from the end:
finishing through Block 4 leaves a clean stopping point, with the corpus verified and the pairs
ready to label. Do not cut Block 2 to make room. It is the cheapest kill test.

**Suggested rhythm.** Block 5 goes in 30–45 minute sittings (fatigue lowers label quality, per
`direction.md`), so it spreads naturally across two or three evenings. Blocks 3–4 are best done in
one longer sitting, because Block 4's target lookup depends on Block 3's snope list. The fetch
plan's Step 11 needs two nights with the laptop awake; put Block 2's reading on those evenings.

---

## Week-level exit criteria

- [ ] `r1-arctic-fetch.md` finished: every step's **Done** line met, ending with Step 12 (eight
      Parquet files in `data/corpus/`, `MANIFEST.md` written, no Arctic Shift files left in
      `data/raw/`)
- [ ] The four 2026-09-29 entries reviewed (fetch plan Step 0), and the usernames-in-text PENDING
      decided before fetch plan Step 11
- [ ] One notes file per paper in `docs/prior-work/`, each ending in a one-line verdict on
      criterion 4
- [ ] Snope count for r/politics Sept–Dec 2016 compared against Parekh's r/politics figure
- [ ] Target-recoverability rate for all snopes and for the sample
- [ ] ~100 labeled pairs with a time for each item
- [ ] Zero-shot κ against my labels, with the model, date, and prompt recorded
- [ ] `docs/pilot/results.md` with all four criteria marked met or not met
- [ ] A dated log entry: the direction stands, or it is reopened

---

## Block 1 — Replaced by `r1-arctic-fetch.md` (~11 h)

Work from `r1-arctic-fetch.md`, Steps 0–12. Its steps, tests, **Done** lines, and decision rules
are not repeated here. The original Block 1 (finish the browser download, verify it, re-pull
2016-12-31, write a manifest) is in git history.

Where each part of the old Block 1 went:

| Old item | Now |
|---|---|
| 1.1 Verify the raw files | Fetch plan Step 7 (`verify_raw`) and Step 10 (`verify_parquet`), run on every chunk |
| 1.2 Re-pull 2016-12-31 | Not needed. All four months are re-fetched with exact bounds (fetch plan, "Chunks are calendar months") |
| 1.3 Dated folder and manifest | Fetch plan Step 12. The corpus lives in `data/corpus/arctic_shift/`, not a dated `data/raw/` folder |
| 1.4 Username PENDING | Resolved 2026-09-29 by the cleaned-Parquet entry. Its successor, usernames inside comment text, is settled before fetch plan Step 11 |

**Done when:** fetch plan Step 12 is done. Blocks 3–6 read the corpus it produces.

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

**2.3 Parekh's codebook (0.75 h).** From the paper, write `docs/pilot/codebook.md` in your own words:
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

**Suggested module layout** (reused by R2, so it lives in `src/pp/`). Block 3 reads the cleaned
Parquet corpus. For its folder layout, columns, and types, see `r1-arctic-fetch.md` ("What this
produces" and the cleaning-rule tables). The old `iter_jsonl` over raw files is no longer needed.

```python
# src/pp/snopes.py
FACT_CHECK_DOMAINS: tuple[str, ...] = ("snopes.com", "politifact.com")
def find_fact_check_links(text: str) -> list[str]: ...
    # returns the matched domains; handles http/https, www., m., subdomains, markdown links
def extract_snopes(corpus: Path) -> Iterator[dict]: ...
    # reads only the columns it needs, e.g. pd.read_parquet(corpus / "comments",
    #   columns=["id", "body", "parent_id", "link_id", "created_utc"]), and posts if the
    #   codebook counts them; yields those fields plus domains — no author fields
```

**3.1 Link matcher plus tests (0.75 h).** Write `tests/test_snopes.py` first with the cases that
break naive regexes: `https://www.snopes.com/...`, `snopes.com` with no scheme, `m.snopes.com`,
a markdown link `[text](url)`, `notsnopes.com` (must not match), and the URL inside a quoted
parent (`> ...`), which decide per `codebook.md` whether it counts.

**3.2 Extract (0.5 h).** Read the comments from the corpus, and posts if the codebook counts them. Write
`data/interim/r1/snopes.jsonl`.

**3.3 Replication count (0.75 h).** Count snopes by domain and compare against Parekh's r/politics
figure. Put the numbers in `docs/pilot/results.md` under criterion 1. Criterion 1a was reworded on
2026-12-18 (log): name each difference between your counting rules and theirs (comments, links,
or pairs; which sites; dedup; months; comments deleted or removed since their collection), recount
under their rule where the corpus allows, and report what is left unexplained. It passes if the
unexplained part is no more than 20% of Parekh's count.

**Done when:** the tests pass, `snopes.jsonl` exists, and the results note has the count, Parekh's
count, each named difference with its recount, and the unexplained remainder as a percent of
Parekh's count.

| Failure mode | What it looks like | Response |
|---|---|---|
| Memory | Reading all four months with every column stalls | Read only the columns you need, or one month's file at a time. That is the practice R2 needs anyway |
| Count far too high | 2–3× Parekh | Check whether you're counting links rather than comments, or matching quoted text |
| Count far too low | Under half | Check scheme-less links, `m.` subdomains, and that all four months are in the corpus (fetch plan Step 12 checks this) |

---

## Block 4 — Target reconstruction and the ~100-pair sample (1.5 h)

```python
def resolve_targets(snopes: list[dict], corpus: Path) -> dict[str, dict | None]: ...
    # parent_id "t1_" → comment, "t3_" → post; read back only the needed ids.
    # The corpus `id` column has no prefix (`name` was dropped; fetch plan cleaning rules),
    # so strip "t1_"/"t3_" from parent_id before looking it up.
def is_recoverable(target: dict | None) -> bool: ...
    # present, and body/selftext not "[deleted]" or "[removed]" (text is stored as written).
    # Any author check compares author_hash with hash_author("[deleted]"), not the literal.
def sample_pairs(pairs: list[dict], n: int = 100, seed: int = 20260927) -> list[dict]: ...
```

**4.1 Resolve targets (0.75 h).** Collect the parent ids you need, then read back only those rows
(a Parquet `filters=` on `id`, or one month's file at a time). Snopes in early September whose parent predates 2016-09-01 get counted
separately as boundary cases, not as unrecoverable.

**4.2 Recoverability (0.25 h).** Report the rate over all snopes and over the sample. Criterion 1's
second half needs at least 80% in the sample.

**4.3 Sample and write the labeling file (0.5 h).** Sample 100 pairs with a fixed seed. Write
`data/labels/r1_pilot.csv` with columns `snope_id, parent_id, target_text, snope_text, label,
seconds, notes`. The two ids let the text be re-read from the corpus. No authors, and shuffled so the order doesn't follow time.
*Changed 2026-12-30: two id columns, `snope_id` and `parent_id`, replace the combined `pair_id`.
`snope_id` is already unique, and nothing has to be split to look up text. Also applies to 5.3 and 5.4.*

**Done when:** both recoverability rates are in the results note, and the CSV has 100 rows with
empty label columns.

| Failure mode | What it looks like | Response |
|---|---|---|
| Link-post targets have no text | A `t3_` parent is a bare link | Use the title plus URL as target text; note it in `codebook.md` |
| Sample dominated by one thread | Many pairs share a `link_id` | Note it. Stratifying is R2's job, not R1's |

---

## Block 5 — Label the pairs, timed, then relabel them (3.5 h)

**5.1 A small labeling script (0.5 h).** `scripts/r1_label.py`: shows target and snope, takes a
1–6 key, writes the label and the seconds taken to the CSV, and resumes where it stopped. Per-item
timing is what criterion 2 needs. Batch timing can't give a median.

**5.2 Label in 30–45 minute sittings (1.5 h).** Have `codebook.md` open. Put a short note on any
item you hesitate over; those notes are the start of part (b).

**5.3 Back up the labels after each sitting.** Your labels can't be regenerated (hard rule 7). The
file has no author fields, but its text columns can contain `/u/name` mentions, so where the full
file can go depends on the 2026-09-29 PENDING. Until that is decided, back up `snope_id, parent_id,
label, seconds, notes` alone. The text can be re-read from the corpus.

**5.4 Relabel all 100 items, at least three days after the last 5.2 sitting (1.5 h).** For criterion 3
(changed from 30 items 2026-12-31, log). Shuffle the 100 rows into a new order with a fixed seed, and write
`data/labels/r1_relabel.csv` with empty label columns, so the first labels are not on screen. Label
them with the same script and `codebook.md`. Back it up the same way as 5.3.

**Done when:** 100 labels, a time for each, the 100 relabels, and in the results note: the median
seconds after item 25, and the label distribution next to Parekh's r/politics mix.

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
The comment text sent to a third-party API is public and has no author fields, but it can
contain `/u/name` mentions. Follow the 2026-09-29 PENDING as decided, and note in the results
what was sent.

**6.2 Run it (0.5 h).** `scripts/r1_zero_shot.py`. Store the raw responses. An unparseable
response is recorded as unparseable, not silently turned into Unspecified.

**6.3 κ and the confusion matrix (0.75 h).** Cohen's κ between the model and your labels
(`sklearn.metrics.cohen_kappa_score`, a new dependency), a confusion matrix, and per-class counts.
Criterion 3 (amended 2026-12-31, log): on all 100 items, compute κ between your two
passes (self-agreement) and κ between the model and your first pass. It is met if the model's κ is
at least your self-agreement κ minus 0.10. The 0.10 line decides the
test; note how close the result was. These are signals, not measurements, so also note which classes
the model confuses.
That is what R3 will fight with.

**Done when:** both κ values on the 100, the confusion matrix, and the
model details are in the results note.

---

## Block 7 — Verdict and log entry (1.0 h)

**7.1 Fill in the results table (0.25 h)** in `docs/pilot/results.md`:

| # | Kill criterion | Passes if | Result | Pass? |
|---|---|---|---|---|
| 1a | Snope count vs Parekh r/politics | unexplained gap ≤ 20% of Parekh's count | | |
| 1b | Target recoverable, sample | ≥ 80% | | |
| 2 | Median seconds per item after item 25 | ≤ 180 s | | |
| 3 | Zero-shot κ vs my self-agreement κ, same 100 items | model κ < self κ − 0.10 | | |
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
2. **Backup of the Parquet corpus and the Community Notes snapshot** (~1.5 h), in the form the
   usernames-in-text decision allows. The hash key is backed up in fetch plan Step 0.
3. **R2: corpus reconstruction at scale** (~20 h roadmap, 30–40 h realistic).

## Held pending a decision

- **Backing up the Parquet corpus:** held pending the 2026-09-29 usernames-in-text entry. There are
  no raw files to back up; only the cleaned corpus is kept.
- **R2 and everything after it:** held pending the R1 verdict (Block 7).

## Pace and projection

Last plan (Week 2, July 26 → August 2): 2.5 of 19.5 planned hours delivered. No plan was active
August–September; that time went into documentation, not a scheduled period. At this plan's size,
R1 finishes around October 4, which puts R2 at the start of the Winter Term build.
*(Superseded 2026-10-13: at 4–5 h per week from mid-October, R1 lands around late November, and
Winter Term is evenings only. See `START-HERE.md`.)*
*(2026-10-26: with the fetch plan, R1 is about 22 h, or about five weeks at that pace.)*

## What this week deliberately does NOT do

- **The October 1 proposal.** It is yours to write, it takes time this week, and this plan doesn't
  count those hours. The log now supports naming the direction in it, with R1 described as the
  first step.
- No collection beyond r/politics Sept–Dec 2016. Corpus scope is undecided.
- No other communities. r/The_Donald and r/hillaryclinton belong to R2.
- No fine-tuning. That's R3.
- No database schema. R1 runs on the Parquet corpus; the schema waits for the stack decision.
