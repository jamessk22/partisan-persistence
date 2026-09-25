#!/usr/bin/env python3
"""
Audit instrument for the X Community Notes public dataset.

This is a diagnostic, NOT pipeline code. It answers the open questions in
docs/archive/community-notes-audit/community-notes-audit.md section 7 so the platform decision can be made on
measured numbers instead of documentation. Nothing here should end up in src/pp.

Usage:
    python scripts/audit_community_notes.py --download          # fetch today's snapshot
    python scripts/audit_community_notes.py                     # analyse what's on disk
    python scripts/audit_community_notes.py --date 2026/07/25   # pin a snapshot date

Downloads to data/raw/community_notes/<YYYY-MM-DD>/ and writes a report to
docs/archive/community-notes-audit/community-notes-audit-results.md.

X-era, archived with the audit it served: the X design is set aside (decisions log
2026-09-14). Kept so the audit stays reproducible.

Only Notes and NoteStatusHistory are fetched (~1.3 GB). Ratings is 81 GB and is
not needed for any question here.
"""

from __future__ import annotations

import argparse
import io
import json
import re
import ssl
import sys
import urllib.error
import urllib.request
import zipfile
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pandas as pd

BASE = "https://ton.twimg.com/birdwatch-public-data"
TABLES = ("notes", "noteStatusHistory")
MAX_PARTS = 40  # files are split; stop probing after this many misses in a row

REPO = Path(__file__).resolve().parent.parent
RAW = REPO / "data" / "raw" / "community_notes"
REPORT = REPO / "docs" / "archive" / "community-notes-audit" / "community-notes-audit-results.md"


# ---------------------------------------------------------------- download


def _ssl_context() -> ssl.SSLContext:
    """
    A verifying SSL context that works on stock macOS Python.

    Python installed from python.org ships its own OpenSSL and does *not* read the
    macOS system keychain, so every HTTPS call fails with CERTIFICATE_VERIFY_FAILED
    until you run its bundled `Install Certificates.command`. certifi carries the CA
    bundle and is already a dependency of requests, so prefer it and fall back to
    the default. Verification stays ON in both paths — turning it off to make a
    download work would be an unlogged decision to trust an unauthenticated source,
    on a project whose entire claim is auditability.
    """
    try:
        import certifi

        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        return ssl.create_default_context()


class FetchError(RuntimeError):
    """A failure that is NOT 'this part does not exist'."""


class SnapshotMissing(RuntimeError):
    """This date genuinely has no published snapshot. Distinct from FetchError."""


def _get(url: str) -> bytes | None:
    """
    Fetch a URL. Returns None only for a genuine 404/403 — i.e. 'no such part'.

    Anything else (TLS, DNS, timeout, 5xx) raises. Collapsing those into 'miss'
    made a certificate failure present itself as 'no files found, try an earlier
    date', which sent the reader looking in exactly the wrong place.
    """
    req = urllib.request.Request(url, headers={"User-Agent": "partisan-persistence-audit"})
    try:
        with urllib.request.urlopen(req, timeout=120, context=_ssl_context()) as r:
            return r.read()
    except urllib.error.HTTPError as exc:
        if exc.code in (403, 404):
            return None
        raise FetchError(f"HTTP {exc.code} for {url}") from exc
    except urllib.error.URLError as exc:
        reason = exc.reason
        if isinstance(reason, ssl.SSLCertVerificationError):
            raise FetchError(
                f"TLS certificate verification failed for {url}.\n"
                f"    This is a Python install problem, not a problem with the data.\n"
                f"    Fix, in order of preference:\n"
                f"      1. pip install certifi        (this script uses it automatically)\n"
                f"      2. /Applications/Python\\ 3.x/Install\\ Certificates.command\n"
                f"    Do not disable verification."
            ) from exc
        raise FetchError(f"Network error for {url}: {reason}") from exc


def download_snapshot(snapshot: str, dest: Path) -> None:
    """
    Pull every part of every needed table for one snapshot date.

    snapshot is 'YYYY/MM/DD'. Files are published as <table>-NNNNN.zip, each zip
    containing one .tsv. Part counts change over time, so probe until a miss.
    """
    dest.mkdir(parents=True, exist_ok=True)
    manifest: dict[str, list[str]] = {}

    for table in TABLES:
        parts: list[str] = []
        for i in range(MAX_PARTS):
            name = f"{table}-{i:05d}"
            out = dest / f"{name}.tsv"
            if out.exists():
                parts.append(out.name)
                continue

            url = f"{BASE}/{snapshot}/{table}/{name}.zip"
            print(f"  {url}")
            blob = _get(url)
            if blob is None:
                # try the uncompressed variant before giving up on this part
                blob = _get(f"{BASE}/{snapshot}/{table}/{name}.tsv")
                if blob is None:
                    break
                out.write_bytes(blob)
            else:
                with zipfile.ZipFile(io.BytesIO(blob)) as z:
                    inner = z.namelist()[0]
                    out.write_bytes(z.read(inner))
            parts.append(out.name)
            print(f"    -> {out.name} ({out.stat().st_size / 1e6:.1f} MB)")

        if not parts:
            raise SnapshotMissing(f"No {table} files published at {snapshot}")
        manifest[table] = parts

    # Record observed headers. X adds columns without warning (repo issue #396);
    # an archive without its header is an archive you cannot trust later.
    headers = {}
    for table, parts in manifest.items():
        first = dest / parts[0]
        with first.open(encoding="utf-8") as fh:
            headers[table] = fh.readline().rstrip("\n").split("\t")

    (dest / "manifest.json").write_text(
        json.dumps(
            {
                "snapshot": snapshot,
                "fetched_utc": datetime.now(timezone.utc).isoformat(),
                "files": manifest,
                "headers": headers,
            },
            indent=2,
        )
    )
    print(f"\n  manifest written: {dest / 'manifest.json'}")


# ---------------------------------------------------------------- load


# noteId and tweetId are 19-digit snowflake IDs. If pandas infers int64 they
# survive; but a single blank or malformed cell anywhere in the file promotes the
# whole column to float64, and float64 carries only ~15 significant digits. IDs
# then collapse onto shared values *silently* — distinct posts merge into one.
# Measured on a 3,200-post fixture: one blank tweetId reduced the distinct-post
# count to 1,213. That would inflate every "same claim, multiple posts" number in
# this audit, which is the number the audit exists to produce. Always read as str.
ID_COLUMNS = ("noteId", "tweetId", "ratedOnTweetId", "participantId", "suggestionId")


def load(dest: Path, table: str, usecols: list[str] | None = None) -> pd.DataFrame:
    """Concatenate every part of a table. Parse by header name, never position."""
    parts = sorted(dest.glob(f"{table}-*.tsv"))
    if not parts:
        raise SystemExit(f"No {table} files in {dest}. Run with --download first.")

    # Build the dtype map from the header actually present, so a column X has
    # added or removed does not raise.
    with parts[0].open(encoding="utf-8") as fh:
        header = fh.readline().rstrip("\n").split("\t")
    wanted = set(header) & set(ID_COLUMNS)
    if usecols is not None:
        wanted &= set(usecols)
    dtypes = {c: "string" for c in wanted}

    frames = [
        pd.read_csv(
            p, sep="\t", usecols=usecols, dtype=dtypes, low_memory=False, on_bad_lines="warn"
        )
        for p in parts
    ]
    df = pd.concat(frames, ignore_index=True)

    for c in wanted:  # blanks read as <NA>; keep them out of groupby keys
        df[c] = df[c].str.strip().replace("", pd.NA)
    return df


def to_dt(series: pd.Series) -> pd.Series:
    """Millis-since-epoch -> UTC datetime. Sentinels (-1, 0, NaN) become NaT."""
    s = pd.to_numeric(series, errors="coerce")
    s = s.where(s > 0)
    return pd.to_datetime(s, unit="ms", utc=True)


# ---------------------------------------------------------------- analysis


def normalise(text: str) -> str:
    """Aggressive normalisation for the near-duplicate floor estimate."""
    text = text.lower()
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return " ".join(text.split())


def shingles(text: str, k: int = 5) -> set[str]:
    words = text.split()
    if len(words) < k:
        return {" ".join(words)} if words else set()
    return {" ".join(words[i : i + k]) for i in range(len(words) - k + 1)}


def analyse(dest: Path) -> str:
    out: list[str] = []

    def say(line: str = "") -> None:
        print(line)
        out.append(line)

    say(f"# Community Notes audit — measured results")
    say()
    say(f"Snapshot directory: `{dest.name}`  ")
    say(f"Run: {datetime.now(timezone.utc).isoformat()}")
    say()

    notes = load(
        dest,
        "notes",
        usecols=["noteId", "tweetId", "createdAtMillis", "classification", "summary", "isMediaNote"],
    )
    nsh = load(dest, "noteStatusHistory")
    say(f"Notes rows: **{len(notes):,}**  ")
    say(f"NoteStatusHistory rows: **{len(nsh):,}**")
    say()

    notes["created"] = to_dt(notes["createdAtMillis"])
    nsh["first_non_nmr"] = to_dt(nsh["timestampMillisOfFirstNonNMRStatus"])

    # Tolerate schema drift: X adds and removes columns without a version bump
    # (repo issue #396). A missing column should degrade the report, not abort it.
    wanted = [
        "noteId",
        "firstNonNMRStatus",
        "first_non_nmr",
        "mostRecentNonNMRStatus",
        "currentStatus",
        "lockedStatus",
        "timestampMillisOfRetroLock",
    ]
    missing = [c for c in wanted if c not in nsh.columns]
    if missing:
        say(f"> **Schema drift:** NoteStatusHistory is missing {missing}. "
            "Affected sections are degraded, not aborted. Investigate before trusting this run.")
        say()
        for c in missing:
            nsh[c] = pd.NA

    df = notes.merge(nsh[wanted], on="noteId", how="left")

    # A note with no NoteStatusHistory row means either "never scored" or a broken
    # join. Either way it is unusable, and a large share here means something is
    # wrong upstream (truncated download, ID corruption) rather than in the data.
    unjoined = (~notes["noteId"].isin(set(nsh["noteId"].dropna()))).sum()
    say(f"Notes with no NoteStatusHistory row: **{unjoined:,}** ({unjoined / len(notes):.1%}) "
        "— expect a small figure; a large one means a truncated download or a broken join.")
    say()

    crh = df[df["firstNonNMRStatus"] == "CURRENTLY_RATED_HELPFUL"].copy()

    # --- Q5: volume ------------------------------------------------------
    say("## Q5 — Volume")
    say()
    say(f"- Date range: {df['created'].min():%Y-%m-%d} to {df['created'].max():%Y-%m-%d}")
    say(f"- Notes that ever reached CRH: **{len(crh):,}** ({len(crh) / len(df):.2%})")
    say()
    say("Published (first-CRH) notes per month, last 18 months:")
    say()
    per_month = crh.set_index("first_non_nmr").resample("MS").size().tail(18)
    say("| Month | Published notes |")
    say("|---|---|")
    for ts, n in per_month.items():
        say(f"| {ts:%Y-%m} | {n:,} |")
    say()

    # --- Q3: status tiers ------------------------------------------------
    say("## Q3 — Status tiers (usable sample for the primary specification)")
    say()
    retro = pd.to_numeric(crh["timestampMillisOfRetroLock"], errors="coerce").fillna(0) > 0
    tier1 = (crh["lockedStatus"] == "CURRENTLY_RATED_HELPFUL") & ~retro
    tier2 = (~tier1) & (~retro) & (crh["currentStatus"] == "CURRENTLY_RATED_HELPFUL")
    tier3 = (~tier1) & (~tier2) & (~retro)
    say(f"- Tier 1, locked CRH (clean onset): **{tier1.sum():,}** ({tier1.mean():.1%} of CRH)")
    say(f"- Tier 2, currently CRH but unlocked: {tier2.sum():,} ({tier2.mean():.1%})")
    say(f"- Tier 3, flipped out of CRH: {tier3.sum():,} ({tier3.mean():.1%})")
    say(f"- Excluded, retro-locked 2023-01-20 artifact: {retro.sum():,}")
    say()
    say("Transition matrix, first status -> latest status (CRH notes only):")
    say()
    say("```")
    say(str(pd.crosstab(crh["firstNonNMRStatus"], crh["mostRecentNonNMRStatus"].fillna("(none)"))))
    say("```")
    say()

    # --- Q4: publication lag --------------------------------------------
    say("## Q4 — Publication lag (the pre-treatment window)")
    say()
    say("Days from note written to first CRH. This number sets how much")
    say("pre-treatment polling is possible; subtract 2 days for the snapshot lag.")
    say()
    crh["lag_days"] = (crh["first_non_nmr"] - crh["created"]).dt.total_seconds() / 86400
    lag = crh[(crh["lag_days"] >= 0) & (crh["lag_days"] < 1000)]
    say("| Year | n | median | p25 | p75 | share >= 3d |")
    say("|---|---|---|---|---|---|")
    for year, grp in lag.groupby(lag["created"].dt.year):
        say(
            f"| {year} | {len(grp):,} | {grp['lag_days'].median():.1f} | "
            f"{grp['lag_days'].quantile(.25):.1f} | {grp['lag_days'].quantile(.75):.1f} | "
            f"{(grp['lag_days'] >= 3).mean():.1%} |"
        )
    say()
    say("**Read this carefully.** The usable pre-treatment window is (lag - 2 days).")
    say("The 'share >= 3d' column is the fraction of published notes where a")
    say("prospective baseline is possible at all. If that share is low in recent")
    say("years, the design in audit section 6 does not work.")
    say()

    # --- Q6: multiple notes per post -------------------------------------
    say("## Q6 — Posts carrying multiple notes")
    say()
    per_tweet = df.groupby("tweetId").size()
    say(f"- Distinct posts noted: **{len(per_tweet):,}**")
    say(f"- Posts with >1 note: **{(per_tweet > 1).sum():,}** ({(per_tweet > 1).mean():.1%})")
    say(f"- Max notes on one post: {per_tweet.max():,}")
    say()
    crh_per_tweet = crh.groupby("tweetId").size()
    say(f"- Posts with >1 *published* note: {(crh_per_tweet > 1).sum():,}")
    say()

    # --- Q2: media notes -------------------------------------------------
    say("## Q2 — Media notes (X's own recirculation signal)")
    say()
    media = pd.to_numeric(df["isMediaNote"], errors="coerce").fillna(0).astype(int)
    say(f"- Media notes: **{media.sum():,}** ({media.mean():.1%} of all notes)")
    recent = df[df["created"] >= df["created"].max() - timedelta(days=365)]
    rmedia = pd.to_numeric(recent["isMediaNote"], errors="coerce").fillna(0).astype(int)
    say(f"- Media notes, last 12 months: {rmedia.sum():,} ({rmedia.mean():.1%})")
    say()
    say("A media note applies to every post containing that image, so a high share")
    say("here is direct evidence that content recirculates across posts.")
    say()

    # --- Q1: repeat-noting floor ----------------------------------------
    say("## Q1 — Repeat-noting rate (lexical floor)")
    say()
    say("Near-duplicate detection over `summary` for published notes. This is a")
    say("**floor**: it catches copy-paste and boilerplate, and misses paraphrase.")
    say("The semantic rate is strictly higher. Treat a high floor as strong")
    say("evidence the construct is real, and a low floor as weak evidence against.")
    say()

    # Measured on two populations deliberately. Published notes are the treatment
    # population, but the construct being tested is whether a *claim* keeps
    # resurfacing — and an unpublished note is still evidence that it did. If the
    # two rates diverge sharply, that divergence is itself a finding: it means
    # recurring claims are systematically harder or easier to get published.
    for label, pop in (("all notes", df), ("published (CRH) notes only", crh)):
        s = pop.dropna(subset=["summary", "tweetId"]).copy()
        s["norm"] = s["summary"].astype(str).map(normalise)
        s = s[s["norm"].str.split().str.len() >= 8]
        if not len(s):
            continue
        e = s.groupby("norm")["tweetId"].nunique()
        say(f"- {label}: {len(s):,} notes -> {(e > 1).sum():,} exact-duplicate clusters "
            f"spanning >1 post, covering {e[e > 1].sum():,} posts")
    say()

    sample = crh.dropna(subset=["summary"]).copy()
    if len(sample) > 60_000:
        sample = sample.sample(60_000, random_state=0)
    sample["norm"] = sample["summary"].astype(str).map(normalise)
    sample = sample[sample["norm"].str.split().str.len() >= 8]

    exact = sample.groupby("norm")["tweetId"].nunique()
    repeated = exact[exact > 1]
    say(f"- Sampled published notes: {len(sample):,}")
    say(f"- Exact normalised duplicates spanning >1 post: **{len(repeated):,}** clusters")
    say(f"- Notes in such a cluster: {exact[exact > 1].sum():,}")
    if len(repeated):
        say(f"- Largest cluster: {repeated.max():,} distinct posts")
    say()

    # cheap shingle-overlap pass over the largest bucket by first 4 words,
    # to catch light editing without an O(n^2) all-pairs comparison
    sample["bucket"] = sample["norm"].str.split().str[:4].str.join(" ")
    near = 0
    checked = 0
    skipped_buckets = 0
    skipped_notes = 0
    for _, grp in sample.groupby("bucket"):
        if len(grp) > 300:
            # Skipped only to bound the O(n^2) comparison. These are the *largest*
            # repeated-boilerplate groups, so skipping them pushes the floor down.
            skipped_buckets += 1
            skipped_notes += len(grp)
            continue
        if len(grp) < 2:
            continue
        sigs = [shingles(t) for t in grp["norm"]]
        tweets = grp["tweetId"].tolist()
        for i in range(len(sigs)):
            for j in range(i + 1, len(sigs)):
                checked += 1
                if tweets[i] == tweets[j]:
                    continue
                u = len(sigs[i] | sigs[j])
                if u and len(sigs[i] & sigs[j]) / u >= 0.5:
                    near += 1
                    break
    say(f"- Near-duplicate pairs across distinct posts (Jaccard>=0.5 on 5-grams): **{near:,}**")
    say(f"  (from {checked:,} candidate comparisons within first-4-word buckets)")
    if skipped_buckets:
        say(f"- **Not compared:** {skipped_buckets:,} buckets holding {skipped_notes:,} notes "
            f"({skipped_notes / len(sample):.1%} of the sample) exceeded the 300-row cap. "
            "These are the largest repeated-phrasing groups, so the figure above is a floor "
            "under a floor. If this share is large, the true lexical repeat rate is much higher.")
    say()

    say("### Interpretation")
    say()
    say("These lexical numbers do not settle the question — they size it. The real")
    say("test is running the sentence-transformer retrieval stage over note summaries")
    say("and inspecting clusters by hand. If the floor above is already meaningful,")
    say("that is worth doing. If it is near zero, the repeat-noting proxy is probably")
    say("not the signal to build on, and audit section 6's engagement design is the")
    say("stronger path.")
    say()

    say("## Classification mix")
    say()
    say("```")
    say(str(df["classification"].value_counts(dropna=False)))
    say("```")

    return "\n".join(out)


# ---------------------------------------------------------------- main


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--download", action="store_true", help="fetch the snapshot first")
    ap.add_argument("--date", help="snapshot date as YYYY/MM/DD (default: yesterday UTC)")
    ap.add_argument(
        "--walk-back",
        type=int,
        default=7,
        help="days to step back if a date has no snapshot (default 7; 0 to disable)",
    )
    args = ap.parse_args()

    start = (
        datetime.strptime(args.date, "%Y/%m/%d").date()
        if args.date
        else datetime.now(timezone.utc).date() - timedelta(days=1)
    )
    dest = RAW / start.strftime("%Y-%m-%d")

    if args.download:
        # X releases daily "on a best-effort basis" with no uptime guarantee, so an
        # absent date is expected operation, not an error. Walk back until one lands.
        # A FetchError is different in kind and must not be retried away.
        attempts = range(args.walk_back + 1) if args.walk_back else range(1)
        for offset in attempts:
            day = start - timedelta(days=offset)
            snapshot = day.strftime("%Y/%m/%d")
            dest = RAW / day.strftime("%Y-%m-%d")
            print(f"Downloading snapshot {snapshot} -> {dest}")
            try:
                download_snapshot(snapshot, dest)
                break
            except SnapshotMissing as exc:
                print(f"  {exc}; stepping back a day")
                if not any(dest.iterdir()):
                    dest.rmdir()
            except FetchError as exc:
                raise SystemExit(f"\nDownload failed — this is not a missing snapshot.\n\n{exc}")
        else:
            raise SystemExit(
                f"No snapshot found in the {args.walk_back + 1} days before "
                f"{start:%Y-%m-%d}. Check https://x.com/i/communitynotes/download-data "
                "for the current date stamp."
            )
        print()

    if not dest.exists():
        existing = sorted(RAW.glob("*")) if RAW.exists() else []
        if not existing:
            raise SystemExit("No snapshot on disk. Run with --download.")
        dest = existing[-1]
        print(f"Using most recent local snapshot: {dest.name}\n")

    report = analyse(dest)
    REPORT.write_text(report + "\n")
    print(f"\nReport written to {REPORT}")


if __name__ == "__main__":
    main()
