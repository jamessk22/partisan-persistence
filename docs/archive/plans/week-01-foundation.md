> **SEALED 2026-07-26.** Window closed 2026-07-26 (early — see below). Completion
> state marked at each block heading below. Successor plan:
> `docs/implementation-plans/week-02-x-leg-foundation.md`.
>
> ---
>
> **This plan is closed and is no longer the plan of record.** Superseded by
> `week-02-x-leg-foundation.md` (DRAFT). Nothing below is edited except the
> completion markers on each block heading and this banner — the plan is kept as
> written so the record of what was intended stays legible next to what happened.
>
> **Why it closed early.** Reddit closed API access to unaffiliated researchers on
> 2026-07-26 (decisions log, same date), which killed Blocks 2, 4, and 5 outright —
> ~11 of the plan's 23.5 estimated hours. The period's hours went instead to the
> replacement-platform survey, the X-primary design decision, and a Community Notes
> audit over 2.9M notes that disproved the design's first form and replaced it. None
> of that was in this plan.
>
> **Outcome by block:** 0 ◐ PARTIAL · 1 ○ NOT STARTED · 2 ⊘ VOID · 3 ○ NOT STARTED ·
> 4 ⊘ VOID · 5 ⊘ VOID · 6 ○ NOT STARTED · 7 ◐ PARTIAL.
>
> **Week-level exit criteria:** 1 of 6 met (criterion 6, the decisions log, which is
> substantially exceeded). Criteria 3, 4, and 5 are void with Reddit. Criterion 2
> (`research.db` built from a versioned schema) is unmet — `db/schema.sql` is an
> empty file. **Both anti-criteria hold**: no usernames stored anywhere, no keys in
> git history, no out-of-scope data source touched.
>
> Carryover and re-estimated hours are in the `partisan-persistence-status` memory
> file and are scheduled in the week-02 draft.

---

# Week 1 — Foundation: repo, schema, Reddit ingestion

**Plan window:** Fri July 24 → Thu July 30, 2026
**Budget:** ~3–4 hrs/day ceiling, ~22–26 hrs total
**Covers:** repo/environment setup (pre-Week-1) + spec Week 1 (Reddit ingestion and schema), done thoroughly
**Spec reference:** `partisan-persistence-project-spec.md` § 8, Phase 1, Week 1

---

## How to use this plan

Work is organized as **eight blocks**, not fixed days, because your available hours vary. Each block lists sub-tasks, a time estimate, a definition of done, and known failure modes. Blocks are ordered by dependency — do them in order unless a block is explicitly marked parallel-safe.

**One rule overrides the ordering:** Block 2 (Reddit API registration) has an unknown-latency external dependency, and Block 5 (ingestion running) is what starts data accumulating. Reddit's listing endpoints only reach back so far, so every day ingestion is not running is a day of data you cannot get back. If you have to cut something this week, cut Block 7 polish, never Block 5.

**Time estimate legend:** estimates assume you are writing the code yourself with AI assistance available, not reading tutorials from zero. If a block runs 50% over, stop and note why in the decisions log — that signal matters for planning Weeks 2–6.

---

## Week-level exit criteria

By Thursday July 30 all six of these are true:

1. Git repo initialized, `.gitignore` correct, secrets never committed, first commits pushed.
2. `research.db` exists, created from a versioned `db/schema.sql`, with all six core tables plus operational tables.
3. Reddit OAuth works from Python; a smoke-test script pulls and prints real posts.
4. Ingestion script runs unattended on a loop or schedule, upserting posts and comments, logging every run, surviving network errors without dying.
5. `docs/community-selection.md` drafted: 6–10 subreddits with per-community written ideology justification and citations.
6. `docs/decisions-log.md` exists with at least 6 dated entries covering every choice made this week.

**Anti-criteria (things that must NOT be true):** no author usernames stored anywhere in the DB; no API keys in git history; no data source touched outside Reddit / Community Notes / ClaimReview.

---

## Block 0 — Repo and environment setup — ◐ PARTIAL — completed through 0.6

> Repo, `.gitignore` (verified clean), `.env`, pinned `requirements.txt` /
> `requirements.lock.txt`, git init, commits, and GitHub remote all done. **0.7's
> definition of done is not met:** `config.py` has a typo (`REDIT_USER_AGENT`) and
> still `_require()`s four Reddit vars, so importing it raises; every other module in
> `src/pp/` is a 0-byte placeholder. `pandas` is used by the audit script but is
> absent from `requirements.txt`, which violates the pinning policy set in 0.3.
> Carried forward at 1.5 h.

**Estimate: 2.5 hrs** · Parallel-safe with nothing (do first) · Dependencies: none

This is the block spec Week 1 assumes but doesn't spell out. Doing it properly now prevents a mid-August afternoon spent untangling a leaked API key or an unreproducible environment.

### 0.1 Decide the repo root (10 min)

Use the existing folder `partisan-persistence/` as the repo root. It was renamed from `PartisanPersistance` on July 25, 2026 to fix a typo — done before `git init`, which is the right time, since renaming after would have meant re-pointing tooling and scheduled tasks at a moved path. Use the same name for the public GitHub repo so the local path and the remote match, and note the name in the decisions log.

### 0.2 Create the directory structure (20 min)

```
partisan-persistence/
├── CLAUDE.md
├── README.md
├── .gitignore
├── .env.example                # committed; documents required vars, no values
├── .env                        # NEVER committed
├── requirements.txt
├── pyproject.toml              # optional; only if you want `pip install -e .`
├── docs/
│   ├── misinformation-persistence-project-spec.md   # move existing here
│   ├── project-context-summary.md                   # move existing here
│   ├── decisions-log.md                             # new, Block 7
│   ├── community-selection.md                       # new, Block 4
│   └── study-window.md                              # new, Block 6
├── implementation-plans/        # gitignored — kept private, never committed
│   └── week-01-foundation.md                        # this file
├── db/
│   ├── schema.sql              # authoritative DDL, versioned
│   └── migrations/             # empty for now; 002_*.sql etc. later
├── src/pp/
│   ├── __init__.py
│   ├── config.py               # env loading, constants
│   ├── db.py                   # connection helper, pragma setup, upserts
│   ├── hashing.py              # author pseudonymization
│   ├── reddit_client.py        # PRAW session factory
│   ├── ingest_reddit.py        # the ingestion logic
│   └── cli.py                  # argparse entry point
├── scripts/
│   ├── init_db.py              # applies schema.sql to a fresh research.db
│   ├── backup_db.py            # dated copy of research.db
│   └── smoke_reddit.py         # Block 2 credential test
├── tests/
│   ├── test_hashing.py
│   ├── test_db.py
│   └── fixtures/
└── data/                       # gitignored entirely
    ├── research.db
    └── backups/
```

**Why `src/pp/`:** a package (rather than loose scripts) means `from pp.db import connect` works identically from a cron job, a test, and a notebook. Loose scripts break the moment you run them from a different working directory — which cron always does.

### 0.3 Python environment (25 min)

```bash
cd partisan-persistence
python3 -m venv .venv
source .venv/bin/activate
python -V          # record this exact version in the decisions log
```

`requirements.txt` for Week 1 is three packages: `praw`, `python-dotenv`, `requests`. **Pin exact versions, not ranges** — you will run this pipeline in August and again in December, and a dependency that silently upgrades between those runs is a reproducibility hole in a paper whose central claim is auditability.

Install unpinned once, then freeze whatever actually resolved today:

```bash
pip install praw python-dotenv requests
pip freeze > requirements.lock.txt      # commit this
pip show praw | grep -i version         # write this number into the decisions log
```

Then write the resolved versions back into `requirements.txt` as `==` pins. Latest as of late July 2026 is praw 8.x — verify the read-only constructor pattern in Block 2.2 against the installed version's own docs rather than assuming the 7.x API, and note the version in the decisions log so a future you knows which docs applied.

Do not upgrade any of these mid-project without a decisions-log entry and a re-run of the Block 5 verification checks.

Do **not** install spaCy, sentence-transformers, torch, or FAISS this week. They are Week 3 dependencies, they are large, and installing them now means debugging a torch/CUDA issue during a week whose actual job is data plumbing.

### 0.4 `.gitignore` (10 min)

```gitignore
# secrets
.env
*.pem

# data — none of this belongs in git
data/
*.db
*.db-wal
*.db-shm
*.sqlite3

# python
.venv/
__pycache__/
*.pyc
.pytest_cache/
.ipynb_checkpoints/

# os
.DS_Store

# private planning docs — not for the public repo
implementation-plans/
```

**Critical:** `data/`, `.env`, and `implementation-plans/` must be in `.gitignore` *before* your first `git add`. A secret committed and then deleted still lives in git history, and the only clean fix is rewriting history or rotating the credential — the same is true for planning docs you decide later you want private.

### 0.5 `.env.example` and `config.py` (25 min)

`.env.example` (committed — names only, no values):

```
REDDIT_CLIENT_ID=
REDDIT_CLIENT_SECRET=
REDDIT_USER_AGENT=script:partisan-persistence:v0.1 (by /u/YOUR_USERNAME)
AUTHOR_HASH_SALT=
DB_PATH=data/research.db
```

`src/pp/config.py`:

```python
import os
from pathlib import Path
from dotenv import load_dotenv

REPO_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(REPO_ROOT / ".env")

def _require(name: str) -> str:
    v = os.getenv(name)
    if not v:
        raise RuntimeError(f"Missing required env var: {name}. See .env.example")
    return v

REDDIT_CLIENT_ID     = _require("REDDIT_CLIENT_ID")
REDDIT_CLIENT_SECRET = _require("REDDIT_CLIENT_SECRET")
REDDIT_USER_AGENT    = _require("REDDIT_USER_AGENT")
AUTHOR_HASH_SALT     = _require("AUTHOR_HASH_SALT")
DB_PATH              = REPO_ROOT / os.getenv("DB_PATH", "data/research.db")
```

Fail loudly on missing config. A pipeline that silently runs with a missing salt and writes unsalted hashes is worse than one that crashes.

Generate the salt once and never change it — changing it after ingestion starts means the same author hashes to two different values, which quietly breaks any per-author aggregation you might want later:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Store that value in `.env`, and **also** store a copy somewhere outside the repo (password manager). If you lose it you cannot re-derive hashes consistently with already-ingested data.

### 0.6 Git init and first commit (20 min)

```bash
git init
git add .gitignore .env.example requirements.txt requirements.lock.txt
git commit -m "Repo scaffold: gitignore, env template, pinned deps"
git add docs/ CLAUDE.md README.md src/ scripts/ tests/
git commit -m "Move planning docs into docs/, add package skeleton"
```

`implementation-plans/` is gitignored and stays local-only — these are working plans, not part of the public artifact.

Then verify nothing sensitive is tracked:

```bash
git ls-files | grep -E "\.env$|\.db$|implementation-plans/"   # must return nothing
```

Create the GitHub repo (private for now — flip to public at release time, per spec § 11) and push.

### 0.7 Definition of done

- [ ] `source .venv/bin/activate && python -c "import praw; print(praw.__version__)"` works
- [ ] `git ls-files` shows no `.env`, no `.db`, no `data/`, no `implementation-plans/`
- [ ] `python -c "from pp.config import DB_PATH; print(DB_PATH)"` prints an absolute path (run from repo root with `PYTHONPATH=src`, or `pip install -e .`)
- [ ] Repo pushed to GitHub

### 0.8 Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: pp` | `src/` not on path | `pip install -e .` with a minimal `pyproject.toml`, or export `PYTHONPATH=src` in your run script |
| `.env` shows in `git status` | gitignore added after first `git add` | `git rm --cached .env`, then verify with `git ls-files` |
| `load_dotenv` finds nothing under cron | relative path resolution | Already handled — `config.py` resolves `.env` from `__file__`, not cwd |

---

## Block 1 — Schema design and creation — ○ NOT STARTED

> `db/schema.sql` exists as a 0-byte file and `data/research.db` has no tables;
> `db.py` and `init_db.py` are empty. Design decisions A–D survive as reasoning, but
> the DDL below is Reddit-shaped: `posts` and `comments` do not describe the X leg.
> `fact_checks`, `claims`, and `matches` carry over intact. Carried forward as a
> **redesign** rather than a transcription, re-estimated at 4.5 h.

**Estimate: 3.5 hrs** · Dependencies: Block 0 · Parallel-safe with Block 2

Do this before ingestion. Writing the ingestion script against a schema you're still inventing produces a schema shaped by whatever was convenient in the loop, which is backwards.

### 1.1 Schema design decisions to make explicitly (45 min)

Make these four calls and write each into the decisions log — they are exactly the kind of choice the spec's auditability claim depends on.

**Decision A — surrogate keys vs. Reddit IDs as primary keys.**
Use integer surrogate `id` primary keys with a `UNIQUE` constraint on the Reddit ID. Reddit's base-36 IDs (`t3_abc123`) are stable, but surrogate keys keep joins narrow and let you add a second platform later without a type conflict. Store the Reddit ID *without* the `t3_`/`t1_` prefix, and record the prefix convention in the log so future-you doesn't double-prefix.

**Decision B — score volatility.**
A post's score changes for days after posting. A single `score` column records the value *at ingestion time*, which is a moving target and not comparable across posts ingested at different ages. Week 1 resolution: store `score` plus `score_observed_utc`, and add `first_seen_utc` / `last_seen_utc`. Do **not** build a score-snapshot time series this week — your outcome variable is *mention counts*, not scores (spec § 7.1). Log the decision that score is metadata, not an outcome variable, so you don't rediscover this in October.

**Decision C — deleted and removed content.**
Reddit returns `[deleted]` (user removed) and `[removed]` (moderator removed) as body text, and `author is None` for deleted accounts. Store the literal marker text and set a `is_deleted` flag rather than discarding the row — a removed post is still evidence that a claim was posted, and silently dropping moderator-removed content in political subreddits would bias your counts in exactly the direction you're studying. Log this; it is a real methodological choice and a reviewer will ask.

**Decision D — comment tree depth.**
Full comment trees via `replace_more(limit=None)` cost one extra API call per "load more" node and can turn a single 2,000-comment thread into hundreds of requests. For Week 1, use `replace_more(limit=0)` (drop the MoreComments stubs, keep everything already loaded — typically the top several hundred comments). Record the cap. Revisit in Week 2 once you can measure actual ingestion throughput against the rate limit.

### 1.2 Write `db/schema.sql` (75 min)

```sql
-- Partisan Persistence — schema v1
-- Applied by scripts/init_db.py. Never edit a live DB by hand;
-- add db/migrations/00N_*.sql and record it in schema_version.

PRAGMA foreign_keys = ON;

-- ---------------------------------------------------------------
-- Operational
-- ---------------------------------------------------------------

CREATE TABLE IF NOT EXISTS schema_version (
    version      INTEGER PRIMARY KEY,
    applied_utc  REAL    NOT NULL,
    note         TEXT
);

CREATE TABLE IF NOT EXISTS ingestion_runs (
    id                INTEGER PRIMARY KEY,
    started_utc       REAL NOT NULL,
    finished_utc      REAL,
    community_id      INTEGER REFERENCES communities(id),
    listing           TEXT,      -- 'new' | 'top_year' | 'hot' | ...
    posts_seen        INTEGER DEFAULT 0,
    posts_inserted    INTEGER DEFAULT 0,
    posts_updated     INTEGER DEFAULT 0,
    comments_seen     INTEGER DEFAULT 0,
    comments_inserted INTEGER DEFAULT 0,
    status            TEXT,      -- 'ok' | 'partial' | 'error'
    error_text        TEXT
);

-- ---------------------------------------------------------------
-- Core entities
-- ---------------------------------------------------------------

CREATE TABLE IF NOT EXISTS communities (
    id                  INTEGER PRIMARY KEY,
    platform            TEXT NOT NULL DEFAULT 'reddit',
    name                TEXT NOT NULL,          -- 'politics' (no r/ prefix)
    ideology_label      TEXT NOT NULL,          -- 'left' | 'right' | 'mixed' | 'control'
    ideology_confidence TEXT,                   -- 'high' | 'medium' | 'low'
    justification_ref   TEXT,                   -- anchor into docs/community-selection.md
    active              INTEGER NOT NULL DEFAULT 1,
    added_utc           REAL NOT NULL,
    UNIQUE (platform, name)
);

CREATE TABLE IF NOT EXISTS posts (
    id                 INTEGER PRIMARY KEY,
    community_id       INTEGER NOT NULL REFERENCES communities(id),
    reddit_id          TEXT NOT NULL,           -- base36, no 't3_' prefix
    author_hash        TEXT,                    -- NULL if account deleted
    title              TEXT NOT NULL,
    body               TEXT,                    -- selftext; NULL for link posts
    url                TEXT,
    is_self            INTEGER,
    created_utc        REAL NOT NULL,
    score              INTEGER,
    num_comments       INTEGER,
    upvote_ratio       REAL,
    is_deleted         INTEGER NOT NULL DEFAULT 0,
    over_18            INTEGER,
    permalink          TEXT,
    first_seen_utc     REAL NOT NULL,
    last_seen_utc      REAL NOT NULL,
    score_observed_utc REAL,
    UNIQUE (reddit_id)
);

CREATE INDEX IF NOT EXISTS idx_posts_community_created
    ON posts (community_id, created_utc);
CREATE INDEX IF NOT EXISTS idx_posts_created
    ON posts (created_utc);

CREATE TABLE IF NOT EXISTS comments (
    id                 INTEGER PRIMARY KEY,
    post_id            INTEGER NOT NULL REFERENCES posts(id),
    community_id       INTEGER NOT NULL REFERENCES communities(id),  -- denormalized on purpose
    reddit_id          TEXT NOT NULL,           -- base36, no 't1_' prefix
    parent_reddit_id   TEXT,                    -- with prefix, as Reddit returns it
    author_hash        TEXT,
    body               TEXT,
    created_utc        REAL NOT NULL,
    score              INTEGER,
    depth              INTEGER,
    is_deleted         INTEGER NOT NULL DEFAULT 0,
    first_seen_utc     REAL NOT NULL,
    last_seen_utc      REAL NOT NULL,
    score_observed_utc REAL,
    UNIQUE (reddit_id)
);

CREATE INDEX IF NOT EXISTS idx_comments_post
    ON comments (post_id);
CREATE INDEX IF NOT EXISTS idx_comments_community_created
    ON comments (community_id, created_utc);

-- ---------------------------------------------------------------
-- Fact-check ground truth (populated Week 2 — created now so the
-- schema file is the single authoritative artifact from day one)
-- ---------------------------------------------------------------

CREATE TABLE IF NOT EXISTS fact_checks (
    id                INTEGER PRIMARY KEY,
    publisher         TEXT NOT NULL,
    claim_text        TEXT NOT NULL,
    claimant          TEXT,
    verdict_raw       TEXT,                     -- publisher's own label
    verdict_norm      TEXT,                     -- false|mostly_false|mixed|mostly_true|true
    published_date    TEXT NOT NULL,            -- ISO-8601 'YYYY-MM-DD'
    review_url        TEXT,
    source_api        TEXT,                     -- 'google_fact_check_tools' | 'claimreview_markup'
    retrieved_utc     REAL NOT NULL,
    UNIQUE (publisher, review_url)
);

CREATE INDEX IF NOT EXISTS idx_fact_checks_date
    ON fact_checks (published_date);

-- ---------------------------------------------------------------
-- Pipeline output (populated Weeks 3–4)
-- ---------------------------------------------------------------

CREATE TABLE IF NOT EXISTS claims (
    id                INTEGER PRIMARY KEY,
    source_type       TEXT NOT NULL,            -- 'post_title' | 'post_body' | 'comment'
    source_id         INTEGER NOT NULL,         -- posts.id or comments.id
    community_id      INTEGER REFERENCES communities(id),
    claim_text        TEXT NOT NULL,
    char_start        INTEGER,
    char_end          INTEGER,
    created_utc       REAL NOT NULL,            -- inherited from source, for time series
    extraction_method TEXT NOT NULL,            -- 'rules_v1', 'model_v2', ...
    extracted_utc     REAL NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_claims_source
    ON claims (source_type, source_id);
CREATE INDEX IF NOT EXISTS idx_claims_community_created
    ON claims (community_id, created_utc);

CREATE TABLE IF NOT EXISTS matches (
    id                INTEGER PRIMARY KEY,
    claim_id          INTEGER NOT NULL REFERENCES claims(id),
    fact_check_id     INTEGER NOT NULL REFERENCES fact_checks(id),
    cosine_similarity REAL,
    nli_label         TEXT,
    nli_confidence    REAL,
    pipeline_config   TEXT,                     -- frozen-config hash/tag
    validated         INTEGER,                  -- NULL unlabeled, 1 correct, 0 wrong
    validation_note   TEXT,
    created_utc       REAL NOT NULL,
    UNIQUE (claim_id, fact_check_id, pipeline_config)
);

CREATE INDEX IF NOT EXISTS idx_matches_factcheck
    ON matches (fact_check_id);
```

Two things worth noticing in the above:

- `comments.community_id` is denormalized (derivable via `post_id`). This is deliberate: your central analysis query is "mentions per community per day," and denormalizing removes a join from the query you will run hundreds of times. Log the decision.
- `matches.pipeline_config` is in the uniqueness constraint. This is what lets you re-run the pipeline under a new config without destroying prior results, which the spec's Week 6 freeze-and-rerun step requires.

### 1.3 `scripts/init_db.py` and `src/pp/db.py` (45 min)

`db.py` responsibilities:

```python
def connect(path=DB_PATH, read_only=False) -> sqlite3.Connection
    # sets: PRAGMA foreign_keys = ON
    #       PRAGMA journal_mode = WAL      (concurrent read while ingest writes)
    #       PRAGMA synchronous = NORMAL    (safe with WAL, much faster)
    #       PRAGMA busy_timeout = 5000     (don't crash on transient locks)
    # sets row_factory = sqlite3.Row

def apply_schema(conn, schema_path) -> None      # executescript + record schema_version
def upsert_post(conn, community_id, submission) -> str   # 'inserted' | 'updated'
def upsert_comment(conn, post_id, community_id, comment) -> str
def get_or_create_community(conn, name, ideology_label, ...) -> int
```

Upsert pattern — this is the important one:

```sql
INSERT INTO posts (reddit_id, community_id, author_hash, title, body, url,
                   is_self, created_utc, score, num_comments, upvote_ratio,
                   is_deleted, over_18, permalink,
                   first_seen_utc, last_seen_utc, score_observed_utc)
VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
ON CONFLICT(reddit_id) DO UPDATE SET
    score              = excluded.score,
    num_comments       = excluded.num_comments,
    upvote_ratio       = excluded.upvote_ratio,
    body               = excluded.body,
    is_deleted         = excluded.is_deleted,
    last_seen_utc      = excluded.last_seen_utc,
    score_observed_utc = excluded.score_observed_utc;
```

Note what is *not* updated: `created_utc`, `first_seen_utc`, `author_hash`, `title`. Immutable facts stay immutable; re-ingesting the same post must never rewrite when it was created or when you first saw it.

WAL mode matters here because it lets you query `research.db` from a second terminal while the ingestion loop is writing. Without it you will get `database is locked` every time you get curious mid-run.

### 1.4 Definition of done

- [ ] `python scripts/init_db.py` builds `data/research.db` from scratch with zero errors
- [ ] Running it twice is idempotent (`IF NOT EXISTS` everywhere) and doesn't duplicate `schema_version` rows
- [ ] `sqlite3 data/research.db ".schema"` output matches `db/schema.sql`
- [ ] `PRAGMA foreign_keys` returns 1, `PRAGMA journal_mode` returns `wal`
- [ ] `db/schema.sql` committed

### 1.5 Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| Foreign keys silently ignored | SQLite defaults FKs OFF, per-connection | Set the pragma in `connect()`, not just in the schema file |
| `database is locked` when querying during ingest | Not in WAL mode | `PRAGMA journal_mode=WAL` (persists once set); also set `busy_timeout` |
| Duplicate posts | Uniqueness on the wrong column, or `t3_` prefix inconsistently applied | Normalize the ID at one chokepoint in `db.py`, never at the call site |

---

## Block 2 — Reddit API registration and OAuth smoke test — ⊘ VOID — see decisions log 2026-07-26

> Reddit rejected app registration as a matter of policy. Not carryover; dead.
> `scripts/smoke_reddit.py` remains a 0-byte file and should be deleted.

**Estimate: 1.5 hrs** (plus unknown external wait) · Dependencies: Block 0 · **Start early — parallel-safe with Block 1**

### 2.1 Register the app (30 min)

Go to Reddit's app preferences page (`https://www.reddit.com/prefs/apps`) and create an app of type **script**. Script-type apps are for personal use by their own developer and are the right choice here — a web app type would require a redirect flow you don't need.

You need: a name (`partisan-persistence`), a description, and a redirect URI (`http://localhost:8080` — required by the form even though script apps in read-only mode never use it). What you take away: the **client ID** (the string under the app name) and the **client secret**.

Also read Reddit's Data API Terms and the developer platform docs *this week*, not in October. Your paper will need a paragraph stating exactly which terms you operated under, and whether the terms permit redistributing collected content (spec § 11, deliverable 3, says "to the extent platform terms allow" — this week is when you find out what that means). Write your reading into `docs/decisions-log.md`.

**User agent format matters.** Reddit rate-limits aggressively on generic or spoofed user agents. Use the documented convention: `<platform>:<app id>:<version> (by /u/<username>)`.

### 2.2 Smoke test `scripts/smoke_reddit.py` (30 min)

```python
import praw
from pp.config import REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET, REDDIT_USER_AGENT

reddit = praw.Reddit(
    client_id=REDDIT_CLIENT_ID,
    client_secret=REDDIT_CLIENT_SECRET,
    user_agent=REDDIT_USER_AGENT,
)
print("read_only:", reddit.read_only)          # expect True

sub = reddit.subreddit("politics")
for post in sub.new(limit=5):
    print(post.id, post.created_utc, post.score, post.title[:70])
```

Read-only (application-only OAuth) is all you need — you are never posting, voting, or reading private data. Passing no username/password keeps PRAW in read-only mode, which is both simpler and a smaller credential to protect.

### 2.3 Measure the real constraints yourself (30 min)

Do not take documented limits on faith; measure and record them, because your Week 2 study-window decision depends on the answers.

Write a throwaway script that answers three questions and paste the answers into the decisions log:

1. **How deep does a listing actually go?** Iterate `subreddit.new(limit=None)` and count items until it stops. Reddit's listing endpoints are historically capped around 1,000 items per listing — confirm the number you actually observe. For a high-volume subreddit, 1,000 posts may be only a few days of content. **This is the single most important number you will learn this week**, because it determines whether "trailing 12 months" is achievable via listings at all.
2. **What does `top(time_filter="year")` give you?** Same cap, different slice — top-of-year gives you a year of *high-scoring* posts but is a biased sample by construction. If you use it, that bias must be documented as a limitation.
3. **What is your actual throughput?** Time 100 posts with comments and extrapolate. Check the rate-limit headers PRAW exposes (`reddit.auth.limits`) to see remaining quota and reset time.

**If listings cap at ~1,000 items:** true 12-month backfill is not possible from listings alone. Do not solve this by scraping — hard scope (spec § 10). The honest options, to be decided in Block 6 and Week 2: (a) narrow the study window to forward-collected data plus whatever depth listings give you, and start collecting immediately; (b) use `top(time_filter=...)` slices with the sampling bias documented; (c) evaluate whether an established public research archive of Reddit data exists that is compatible with the API terms — a Week 2 investigation with its own decisions-log entry, not an assumption.

Option (a) is the safe default and is the reason Block 5 is the highest-priority block this week.

### 2.4 Definition of done

- [ ] `reddit.read_only` prints `True` and real post titles appear
- [ ] Credentials in `.env` only; `.env.example` updated if you added a var
- [ ] Observed listing depth, top-of-year behavior, and throughput written into the decisions log with the date
- [ ] Data API terms read; a note on redistribution added to the decisions log

### 2.5 Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| `401 Unauthorized` | Client ID copied from the wrong line (the ID sits *under* the app name, unlabeled) or secret has trailing whitespace | Re-copy carefully; `.strip()` in config |
| `429 Too Many Requests` | Generic user agent, or a loop with no delay | Fix the user agent string first; PRAW handles pacing when the agent is well-formed |
| `prawcore.exceptions.Forbidden` on a specific sub | Private, quarantined, or banned subreddit | Drop it from the community list and note why in `community-selection.md` |
| Listing returns far fewer than expected | Listing cap, or subreddit is low-volume | Expected — this is exactly what 2.3 exists to measure |

---

## Block 3 — Author hashing and privacy — ○ NOT STARTED

> `src/pp/hashing.py` and `tests/test_hashing.py` are both 0-byte files. The rule the
> block enforces is nonetheless satisfied today, vacuously: no usernames are stored
> because nothing is stored. The scheme survives the platform change unchanged — only
> the identifier being hashed differs. Carried forward at 1.0 h.

**Estimate: 1 hr** · Dependencies: Block 0

Small block, non-negotiable rule (spec § 8, CLAUDE.md rule 4). Isolating it means the privacy guarantee lives in one reviewable file rather than being scattered across the ingestion loop.

### 3.1 `src/pp/hashing.py` (30 min)

```python
import hashlib, hmac
from pp.config import AUTHOR_HASH_SALT

def hash_author(author_name: str | None) -> str | None:
    """Pseudonymize a Reddit username. Returns None for deleted/absent authors."""
    if not author_name:
        return None
    return hmac.new(
        AUTHOR_HASH_SALT.encode("utf-8"),
        author_name.lower().encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()
```

Three choices, each worth a decisions-log line:

- **HMAC with a secret salt, not bare SHA-256.** Reddit usernames are public and enumerable; a bare hash of a username is trivially reversible by hashing a username list. The secret salt is what makes this pseudonymization rather than obfuscation theater. The salt never enters the repo.
- **Lowercase before hashing.** Reddit usernames are case-insensitive for lookup but case-preserving in display; without normalization, `SomeUser` and `someuser` become two different authors.
- **`None` for deleted accounts,** not the hash of the string `"[deleted]"` — otherwise every deleted account collapses into one apparent mega-author, which would corrupt any author-level statistic.

### 3.2 Tests `tests/test_hashing.py` (20 min)

- Same name → same hash (determinism)
- Different names → different hashes
- `None`, `""`, `"[deleted]"` → `None`
- Case-insensitivity: `hash_author("Foo") == hash_author("foo")`
- The output is not the raw username and is 64 hex chars

### 3.3 Definition of done

- [ ] `pytest tests/test_hashing.py` passes
- [ ] `grep -ri "author" db/schema.sql` shows only `author_hash` columns — no plaintext username column exists anywhere
- [ ] Salt backed up outside the repo

---

## Block 4 — Community selection and ideology justification — ⊘ VOID — see decisions log 2026-07-26

> X has no bounded communities. Replaced in spec v2 § 4 by claim political valence
> scored from linked media domains against an external media-bias dataset.
> `docs/community-selection.md` stays an empty stub and is void, not pending.

**Estimate: 4 hrs** · Dependencies: Block 2 (to verify subs are accessible) · **Parallel-safe with Blocks 5–6** — this is reading and writing, good for a low-energy session

This is the block most likely to get rushed, and the one a reviewer will attack hardest. The spec is explicit: labels "require written justification based on stated community purpose and prior literature, not intuition."

### 4.1 Build the candidate list (60 min)

Target 3–5 per side, anchored by r/politics (left) and r/conservative (right), per spec § 4.

For each candidate record, in a table: subreddit name, subscriber count, posts/day (measure it — pull `new(limit=200)` and compute the span), stated purpose from the sidebar/description verbatim, moderation posture (is dissent removed? are flairs restricted?), and your proposed label.

Selection criteria to state explicitly before you look at candidates — deciding criteria after seeing the list is how motivated reasoning enters:

- Minimum activity floor (a sub with 3 posts/day yields time series too sparse for interrupted time-series regression)
- Political-topic focus (general-interest subs dilute the signal)
- Public and accessible via API (not quarantined or private)
- Reasonably distinct communities (avoid one sub that is a near-mirror of another)

Also consider adding **one deliberately mixed or non-political control community**. It costs little at ingestion time and gives you a baseline for "how does any claim's circulation decay absent ideological stakes" — which strengthens the decay analysis considerably. Log the decision either way.

### 4.2 Find prior literature (90 min)

Find published work that has assigned ideological labels to specific subreddits, and cite it. The relevant literatures: political polarization on Reddit, echo chamber measurement, misinformation diffusion on social platforms. Look for papers that either (a) label subreddits directly, or (b) derive subreddit ideology empirically from user co-participation or from the political lean of linked news domains.

The strongest justification structure is convergent: your label matches (1) the community's stated self-description, (2) at least one prior published labeling, and (3) an observable behavioral signal such as the lean distribution of domains posted. You do not have to compute (3) this week, but note in the doc whether it is available as a robustness check later — that sentence will be worth a lot when you write the limitations section.

**Where labels conflict or are unavailable, say so in the doc.** A community marked `ideology_confidence = 'low'` with the disagreement written out is far more defensible than a confident label with no basis, and it gives you a natural robustness check (rerun key results excluding low-confidence communities).

### 4.3 Write `docs/community-selection.md` (75 min)

Structure:

1. **Selection criteria** — stated before the candidate list, as written in 4.1
2. **Per-community entries** — one section each with a stable anchor ID (e.g. `#c-politics`) that goes into `communities.justification_ref`:
   - subreddit, subscriber count and date observed, measured posts/day
   - verbatim self-description
   - assigned label + confidence
   - justification paragraph with citations
   - anything that cuts against the label (state it)
3. **Rejected candidates** — which subs you considered and did not include, and why. This section is disproportionately valuable for defending against "you cherry-picked your communities."
4. **Known limitations** — labels are community-level not user-level; communities drift over time; subscriber counts are not activity; US-centric framing

### 4.4 Seed the `communities` table (15 min)

Write `scripts/seed_communities.py` reading from a small committed `db/communities.csv` (name, ideology_label, ideology_confidence, justification_ref) rather than hardcoding rows in Python. The CSV is versioned, diffable, and reviewable — if you change a label in September, `git log` shows exactly when and the decisions log says why.

### 4.5 Definition of done

- [ ] 6–10 communities in `db/communities.csv`, all confirmed accessible via API
- [ ] `docs/community-selection.md` has a justification for every one, with at least one external citation per label where such a source exists
- [ ] Rejected candidates section is non-empty
- [ ] `communities` table populated; every row's `justification_ref` resolves to a real anchor in the doc
- [ ] Decisions-log entry: final community set + one-line rationale

---

## Block 5 — Ingestion script — ⊘ VOID — see decisions log 2026-07-26

> PRAW-based Reddit ingestion. Dead. Its *priority* argument is not: "collect before
> building" transfers intact to Community Notes ingestion, which is the first real
> build item in the week-02 draft. `ingest_reddit.py` and `reddit_client.py` remain
> 0-byte files and should be deleted.

**Estimate: 5.5 hrs** · Dependencies: Blocks 1, 2, 3, 4 · **Highest priority block of the week**

### 5.1 `src/pp/reddit_client.py` (20 min)

Thin factory returning a configured `praw.Reddit`. Keeping it separate from ingestion logic means your tests can pass a fake object without touching the network.

### 5.2 `src/pp/ingest_reddit.py` — core loop (2.5 hrs)

Function shape:

```python
def ingest_subreddit(conn, reddit, community: dict, listing: str = "new",
                     limit: int | None = None, fetch_comments: bool = True,
                     comment_replace_more: int = 0) -> dict:
    """Ingest one listing from one subreddit. Returns run stats dict."""
```

Logic, in order:

1. Open an `ingestion_runs` row with `started_utc`, community, listing. Every run is recorded even if it dies — a silent failed run at 3am is how you lose a week of data without noticing.
2. Iterate the listing. For each submission:
   - Normalize fields: `submission.id` (base36, no prefix), `created_utc` (float epoch UTC — Reddit gives UTC; do not apply any local-timezone conversion, and never store naive local time)
   - `author_hash = hash_author(submission.author.name if submission.author else None)`
   - Detect deleted/removed: `selftext in ("[deleted]", "[removed]")` or author is None
   - Upsert; tally inserted vs updated
3. If `fetch_comments`: `submission.comments.replace_more(limit=comment_replace_more)`, then walk `submission.comments.list()` and upsert each comment with the parent post's DB `id` and `community_id`.
4. Commit per submission-with-comments, not once at the end. A crash 40 minutes in should cost you one post, not the whole run.
5. Close the `ingestion_runs` row with counts and `status='ok'`.

**Two details that cause real bugs:**

- **`created_utc` is a float epoch, and it is UTC despite the confusing history around this field.** Store the raw float. Do all date bucketing at query time with a single documented convention (`date(created_utc, 'unixepoch')` in SQLite). If you convert to local time at ingestion, your "day zero alignment" in the analysis silently shifts by hours and you will not notice until the results look strange in October.
- **PRAW is lazy.** Accessing an attribute on a partially-loaded object triggers a network fetch. Pull every field you need into local variables in one pass; don't touch `submission.foo` inside a conditional deep in the loop and wonder why the run takes 20x longer.

### 5.3 CLI `src/pp/cli.py` (45 min)

```bash
python -m pp.cli ingest --community politics --listing new --limit 500
python -m pp.cli ingest --all --listing new           # every active community
python -m pp.cli ingest --all --listing top_year      # backfill pass
python -m pp.cli status                                # row counts, date coverage, last run per community
```

`status` is worth the 20 minutes it takes. Being able to answer "is ingestion actually working right now" in one command is the difference between noticing a stall in an hour and noticing it in a week.

### 5.4 Error handling and resilience (60 min)

The loop must survive, without dying:

- `prawcore.exceptions.ServerError` (5xx) and `RequestException` → exponential backoff (30s, 60s, 120s, cap ~10 min), then continue to the next item
- `prawcore.exceptions.NotFound` / `Forbidden` on a single item → log, skip, continue
- `Forbidden` on the whole subreddit → mark run `status='error'`, move to the next community, do **not** kill the process
- `KeyboardInterrupt` → close the `ingestion_runs` row cleanly with `status='partial'` and commit before exiting
- Any unexpected exception → write the traceback into `ingestion_runs.error_text`, mark `status='error'`, continue

Log to both stdout and a rotating file in `data/logs/`. Under cron, stdout goes nowhere useful.

### 5.5 First real run (60 min)

Run one community, `--listing new --limit 100`, comments on. Watch it. Then verify by hand in `sqlite3`:

```sql
SELECT COUNT(*) FROM posts;
SELECT COUNT(*) FROM comments;
SELECT c.name, COUNT(*) , MIN(date(p.created_utc,'unixepoch')), MAX(date(p.created_utc,'unixepoch'))
  FROM posts p JOIN communities c ON c.id=p.community_id GROUP BY c.name;
SELECT COUNT(*) FROM posts WHERE author_hash IS NOT NULL AND length(author_hash) != 64;  -- expect 0
SELECT * FROM posts ORDER BY random() LIMIT 3;   -- eyeball three rows against the live site
```

That last one matters: open the actual Reddit permalink for one ingested post and confirm the title, timestamp, and body match what you stored. Automated counts can look perfect while a field-mapping bug quietly puts the wrong content in the wrong column.

Then re-run the *same* command and confirm: post count barely changes, `posts_updated` is high, `posts_inserted` near zero, and no `first_seen_utc` values changed. That proves idempotency, which everything downstream depends on.

### 5.6 Definition of done

- [ ] Full run over all communities completes without dying
- [ ] Re-running is idempotent (verified by the check above)
- [ ] Every run recorded in `ingestion_runs` with sane counts
- [ ] Three posts manually verified against live Reddit
- [ ] Zero plaintext usernames in the DB
- [ ] Killing the process mid-run leaves a clean `partial` row, not a hang

### 5.7 Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| Ingestion crawls | PRAW lazy-loading inside the loop, or `replace_more(limit=None)` | Batch attribute access; keep `replace_more(limit=0)` for now |
| `FOREIGN KEY constraint failed` on comments | Post upsert didn't return the DB `id`, or post insert was skipped | Have `upsert_post` return the row id via `SELECT id FROM posts WHERE reddit_id=?` after upsert (`lastrowid` is unreliable on `DO UPDATE`) |
| Dates look shifted by hours | Local-time conversion at ingestion | Store raw `created_utc` float; convert only at query time |
| Comment counts far below `num_comments` | `replace_more(limit=0)` dropping stubs — expected | Document the cap; revisit in Week 2 |

---

## Block 6 — Unattended operation, backups, study window — ○ NOT STARTED

> `scripts/backup_db.py` is a 0-byte file and `data/backups/` is empty. Splits on
> carryover: **6.2 (backups) carries at 1.5 h** and is more urgent than it looks,
> since the 2.2 GB Community Notes snapshot on disk is already non-regenerable in
> practice. **6.1 (scheduling)** moves to sit with Community Notes ingestion, where
> the cadence argument now lives. **6.3 (`docs/study-window.md`)** is void as written
> — a Reddit listing-depth document — and stays an empty stub until a decisions-log
> entry redefines what a study window means on the X leg.

**Estimate: 3 hrs** · Dependencies: Block 5

### 6.1 Scheduling (60 min)

Two viable approaches — pick one and log the choice:

**Option A — cron + one-shot script (recommended).** `scripts/run_ingest.sh` activates the venv, `cd`s to the repo root, runs `python -m pp.cli ingest --all --listing new`, and appends to a log. Crontab it hourly. Advantage: a crash means one missed hour, not a stopped pipeline; no supervision needed.

**Option B — long-running loop.** A `while True` with a sleep. Simpler conceptually, but requires a process supervisor to survive a crash or a laptop restart, which is more machinery than cron.

Whichever you pick, the important question is **what happens when your laptop is closed.** If this runs on your laptop, ingestion stops when the lid closes — and given the listing-depth constraint, gaps are permanent data loss. Decide this week: accept gaps and document them (honest, cheap), or plan a small always-on host as a Week 2 task (better data, more setup). Either way it goes in the decisions log, and the gap pattern must be reported in the paper's limitations.

Set the hourly cadence against what you measured in 2.3: it should be frequent enough that consecutive `new` listings overlap comfortably. If a community produces 1,000 posts in six hours and you poll every 12, you are dropping posts silently.

### 6.2 Backup script (45 min)

`scripts/backup_db.py`, per CLAUDE.md rule 7:

- Use SQLite's online backup API (`sqlite3.Connection.backup`) rather than `cp` — copying a WAL-mode DB while it's being written produces a corrupt file
- Write to `data/backups/research_YYYY-MM-DD.db`, then gzip
- Keep the last N dailies plus weekly dated copies; print the resulting file size
- Add a weekly cron entry
- **Verify the backup restores**: open the backup, run `PRAGMA integrity_check`, count rows, compare against the source. An unverified backup is a guess.

Also copy one backup off-machine this week (cloud storage). The raw collected data is the one artifact that cannot be regenerated, and a local-only backup does not survive the failure it exists to protect against.

### 6.3 Write `docs/study-window.md` (45 min)

Using the numbers you measured in 2.3, state in writing:

- Earliest post date actually reachable per community and per listing type
- The forward-collection start date (the date ingestion went live — that is now)
- The declared study window, with the reasoning
- Known gaps and their causes (laptop sleep, listing caps, API outages)
- How the window constrains the analysis: how many fact-checks fall inside it, and how much pre-fact-check baseline you have for a debunk published near the window's start edge

That last point deserves thought now rather than in October: a fact-check published two days after your collection begins has essentially no "before" period, so it cannot contribute to a before/after comparison. Your usable fact-check set is therefore narrower than your total fact-check set, and a minimum-baseline rule (e.g. "≥ 14 days of pre-period required") is a design decision worth writing down while the reasoning is fresh.

### 6.4 Definition of done

- [ ] Ingestion runs on a schedule without manual intervention; verified by leaving it overnight and checking `ingestion_runs` in the morning
- [ ] Backup script produces a verified, gzipped, dated copy; one copy stored off-machine
- [ ] `docs/study-window.md` written with real measured numbers, not estimates

---

## Block 7 — Decisions log, tests, and close-out — ◐ PARTIAL — 7.1 complete, 7.2–7.3 not started

> **7.1 is complete and well past its bar** — the log is 27 KB and carries the
> platform closure, the four-platform survey, the X-primary adoption with its
> supersession history, and the audit findings. Entries 4–7 of the listed minimum are
> void with Reddit; what replaced them is longer and better. **7.2 (tests)** not
> started — both test files are 0 bytes; carried at 1.5 h. **7.3 (close-out)** partial
> — status markers are being updated by this sync, but the week-01 retro was not
> written and is dropped rather than carried, since this seal supersedes it.
> Five modified and four untracked files remain uncommitted, including the audit
> script and spec v2.

**Estimate: 2.5 hrs** · Dependencies: all prior blocks

### 7.1 `docs/decisions-log.md` (60 min)

Per CLAUDE.md rule 2, entries are written the day the decision is made. Realistically you will be backfilling some of this week's entries here — that's fine once, but starting Week 2 write them same-day.

Entry format:

```markdown
## 2026-07-24 — Author pseudonymization via salted HMAC-SHA256

**Decision:** Author names are hashed with HMAC-SHA256 using a 32-byte secret salt
stored outside the repository. Deleted accounts store NULL rather than a hash.

**Alternatives considered:** bare SHA-256 (rejected: Reddit usernames are public and
enumerable, so an unsalted hash is reversible by dictionary attack); dropping authors
entirely (rejected: prevents any future per-author aggregation and any deduplication
of a single user spamming one claim).

**Consequences:** the salt must never be rotated or lost; a lost salt makes new
ingestion incompatible with existing rows.
```

Minimum entries for this week:

1. Repo, environment, and dependency pinning policy
2. Schema design decisions A–D from Block 1.1 (surrogate keys, score-as-metadata, deleted-content retention, comment depth cap)
3. Author hashing scheme (above)
4. Community set + ideology labels + confidence levels + rejected candidates
5. Measured API constraints (listing depth, throughput, rate limits) and what they imply
6. Study window definition and the backfill approach chosen
7. Scheduling and backup approach, including the laptop-availability decision

### 7.2 Tests (45 min)

Not comprehensive coverage — just the pieces where a silent bug would corrupt data:

- `test_hashing.py` (Block 3)
- `test_db.py`: schema applies to an in-memory DB; upsert inserts then updates without duplicating; `first_seen_utc` is preserved across an update; foreign keys are enforced
- One fixture-based ingestion test with a fake submission object (no network), confirming field mapping is correct — this is the test that catches "title ended up in the body column"

### 7.3 Close-out (45 min)

- Update the **Current status** section of `CLAUDE.md` with what actually exists
- Update the memory file for this project
- Write a short `implementation-plans/week-01-retro.md`: what took longer than estimated, what you learned about API constraints, what Week 2 needs to absorb
- Commit and push everything; confirm one final time that no secrets, `.db` files, or `implementation-plans/` are tracked
- Confirm ingestion is still running before you close the laptop

---

## Time budget summary

| Block | Work | Est. |
|---|---|---|
| 0 | Repo, venv, gitignore, config, git init | 2.5 h |
| 1 | Schema design + `schema.sql` + `db.py` + `init_db.py` | 3.5 h |
| 2 | Reddit app registration, OAuth smoke test, constraint measurement | 1.5 h |
| 3 | Author hashing + tests | 1.0 h |
| 4 | Community selection + justification doc + seeding | 4.0 h |
| 5 | Ingestion script, CLI, error handling, first verified run | 5.5 h |
| 6 | Scheduling, backups, study window doc | 3.0 h |
| 7 | Decisions log, tests, close-out | 2.5 h |
| | **Total** | **23.5 h** |

At a 3–4 hr/day ceiling over seven days (21–28 hrs available), this fits with modest slack. Blocks 2 and 4 are parallel-safe with the coding blocks — Block 4 in particular is reading and writing rather than debugging, so it's the right thing to do on a tired evening.

**Suggested ordering when hours are short:** 0 → 2 (start early, external dependency) → 1 → 3 → 4 → 5 → 6 → 7.

---

## What this week deliberately does NOT do

Guarding against scope creep (spec § 10, risk 1):

- **No fact-check corpus.** Google Fact Check Tools API is Week 2. Registering the key early is fine; building the ingestion is not.
- **No Community Notes.** Week 2.
- **No claim extraction, spaCy, embeddings, FAISS, or NLI.** Weeks 3–4. Do not install these dependencies this week.
- **No analysis queries beyond sanity checks.** Looking at early results is how validation gets rationalized away later (spec § 10, risk 2). The validation gate exists precisely because early impressions are contaminating.
- **No additional platforms.** Hard scope is Reddit + Community Notes + ClaimReview. If a new source seems tempting, write it in the decisions log as "considered and rejected" and move on.

---

## Rolling into Week 2

Week 2 (spec Phase 1, Week 2) is the fact-check corpus, verdict normalization, and Community Notes load. Three things this week hands it:

1. **Measured API constraints** → determines whether the study window needs revisiting, and whether an archival source needs evaluating.
2. **The `fact_checks` table already created** → Week 2 starts with data loading rather than schema work.
3. **The decisions-log habit** → verdict-vocabulary normalization (spec Week 2) is the single most editorially loaded choice in the project. Mapping fifteen publishers' rating labels onto a five-point scale is a judgment call at every step, and the log is what turns that from a weakness into the auditability claim the paper rests on.
