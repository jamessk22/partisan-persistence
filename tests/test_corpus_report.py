import csv
import json
import shutil
from types import SimpleNamespace

from datetime import datetime, timezone

import pyarrow as pa
import pyarrow.parquet as pq
import pytest

from pp import arctic_fetch as af
from pp import corpus_report as cr
from pp.hashing import hash_author
from fake_arctic import FakeArctic
from test_arctic_clean import AUTHOR, BODY, KEY, SECRETS, assert_no_values, make_comment, make_post
from test_run import COMMENTS, POSTS, start_run, two_done_chunks

VALUE = "VALUE-SENTINEL-in-a-kept-field"
MONTH_CHUNKS = [c for c in af.CHUNKS.values() if c.month is not None]
SEP_COMMENTS = af.CHUNKS["politics/comments-2016-09"]
NOV_POSTS = af.CHUNKS["politics/posts-2016-11"]
DAY = 86400
AUTHOR_HASH = hash_author(AUTHOR, KEY)
MISSING_T = COMMENTS.start + DAY
OCT_FILE = "r_politics_comments.jsonl"


def chunk_records(chunk):
    times = [chunk.start, chunk.start + DAY - 1, chunk.start + DAY, chunk.start + 3 * DAY + 5, chunk.end - 1]
    tag = chunk.month.replace("-", "")
    if chunk.kind == "comments":
        return [make_comment(id=f"c{tag}{i}", created=t, body=f"{BODY} {i}") for i, t in enumerate(times)]
    return [make_post(id=f"p{tag}{i}", created_utc=t, link_flair_text=VALUE) for i, t in enumerate(times)]


def browser_line(r):
    return json.dumps({"id": r["id"], "created_utc": r["created_utc"], "author": AUTHOR, "body": BODY,
                       "score": VALUE}) + "\n"


def write_browser(data_root, name, records):
    raw = data_root / "raw"
    raw.mkdir(parents=True, exist_ok=True)
    (raw / name).write_text("".join(browser_line(r) for r in records), encoding="utf-8")


def write_browser_files(data_root):
    write_browser(data_root, "r_politics_comments.jsonl", [chunk_records(COMMENTS)[i] for i in (1, 1, 3)])
    write_browser(data_root, "r_politics_comments-sep-oct.jsonl",
                  chunk_records(SEP_COMMENTS) + [chunk_records(COMMENTS)[i] for i in (0, 2)])
    write_browser(data_root, "r_politics_posts.jsonl", chunk_records(NOV_POSTS))
    (data_root / "raw/r_politics_posts.parquet").write_bytes(f"ad hoc {AUTHOR}".encode())


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    root = tmp_path_factory.mktemp("full")
    for chunk in MONTH_CHUNKS:
        start_run(root, chunk, chunk_records(chunk))
    write_browser_files(root)
    return root


@pytest.fixture
def full(built, tmp_path):
    shutil.copytree(built, tmp_path, dirs_exist_ok=True)
    return tmp_path


@pytest.fixture(autouse=True)
def api(monkeypatch):
    state = SimpleNamespace(fake=FakeArctic([]), sleeps=[])
    monkeypatch.setattr(cr.af, "make_session", lambda: state.fake)
    monkeypatch.setattr(cr.time, "sleep", state.sleeps.append)
    return state


def compare(data_root, api):
    return cr.browser_comparison(data_root, api.fake, api.sleeps.append)


def oct_result(result):
    return next(f for f in result["files"] if f["file"] == OCT_FILE)


def add_missing_id(data_root, id_="zz999", created=MISSING_T):
    missing = make_comment(id=id_, created=created)
    write_browser(data_root, OCT_FILE, [chunk_records(COMMENTS)[i] for i in (1, 3)] + [missing])
    return missing


def run_main(data_root, capsys):
    code = cr.main(["--data-root", str(data_root)])
    out = capsys.readouterr().out
    return code, out, json.loads(out)


def report_files(data_root):
    corpus = data_root / "corpus/arctic_shift"
    return [corpus / name for name in af.REPORT_FILES]


def assert_no_record_values(text):
    assert_no_values(text)
    for value in (VALUE, AUTHOR_HASH, "fake flair", "example.com", '"author"', '"body"'):
        assert value not in text


# daily_counts

def test_daily_counts_are_zero_filled_per_utc_day(full):
    counts = cr.daily_counts(full)
    for kind in af.KINDS:
        days = list(counts[kind])
        assert len(days) == 122 and days[0] == "2016-09-01" and days[-1] == "2016-12-31"
        assert sum(counts[kind].values()) == 20
    assert counts["comments"]["2016-10-01"] == 2
    assert counts["comments"]["2016-10-02"] == 1
    assert counts["comments"]["2016-10-03"] == 0
    assert counts["comments"]["2016-10-31"] == 1


def test_daily_counts_on_a_partial_corpus(tmp_path):
    two_done_chunks(tmp_path)
    counts = cr.daily_counts(tmp_path)
    assert sum(counts["comments"].values()) == 350
    assert sum(counts["posts"].values()) == 150


def test_daily_counts_csv_and_plot_overwrite_old_copies(full, capsys):
    corpus = full / "corpus/arctic_shift"
    (corpus / "daily_counts.csv").write_text("stale\n")
    (corpus / "daily_counts.png").write_bytes(b"stale")
    assert run_main(full, capsys)[0] == 0
    with open(corpus / "daily_counts.csv", newline="") as f:
        rows = list(csv.reader(f))
    assert rows[0] == ["date", "comments", "posts"]
    assert len(rows) == 123
    assert rows[31] == ["2016-10-01", "2", "2"]
    assert (corpus / "daily_counts.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n")


# corpus_checks

def test_corpus_checks_pass_on_a_clean_corpus(full):
    result = cr.corpus_checks(full)
    assert result["problems"] == []
    for kind in af.KINDS:
        assert result["kinds"][kind] == {"files": 4, "rows": 20, "rows_outside_window": 0,
                                         "duplicate_ids": 0, "duplicate_id_sample": []}


def test_corpus_checks_catch_a_duplicate_id_across_months(tmp_path):
    start_run(tmp_path, SEP_COMMENTS, [make_comment(id="dup01", created=SEP_COMMENTS.start + 5),
                                       make_comment(id="a0001", created=SEP_COMMENTS.start + 6)])
    start_run(tmp_path, COMMENTS, [make_comment(id="dup01", created=COMMENTS.start + 5)])
    result = cr.corpus_checks(tmp_path)
    assert result["kinds"]["comments"]["duplicate_ids"] == 1
    assert result["kinds"]["comments"]["duplicate_id_sample"] == ["dup01"]
    assert result["problems"] == ["comments: 1 duplicate ids across months, e.g. dup01"]


@pytest.mark.parametrize("moved_to", [COMMENTS.start - 1, COMMENTS.end, COMMENTS.end + 5 * DAY])
def test_corpus_checks_catch_a_row_outside_its_chunk(full, moved_to):
    path = af.chunk_paths(COMMENTS, full).parquet
    table = pq.read_table(path)
    times = table["created_utc"].to_pylist()
    times[0] = datetime.fromtimestamp(moved_to, timezone.utc)
    table = table.set_column(table.schema.get_field_index("created_utc"), "created_utc",
                             pa.array(times, table.schema.field("created_utc").type))
    pq.write_table(table, path)
    result = cr.corpus_checks(full)
    assert result["kinds"]["comments"]["rows_outside_window"] == 1
    assert result["problems"] == [
        f"{COMMENTS.key}: 1 rows with created_utc outside [2016-10-01T00:00:00Z, 2016-11-01T00:00:00Z)"]


def test_corpus_checks_catch_a_row_count_mismatch(full):
    path = af.chunk_paths(POSTS, full).provenance
    prov = json.loads(path.read_text())
    path.write_text(json.dumps({**prov, "rows": 6}))
    assert cr.corpus_checks(full)["problems"] == [f"{POSTS.key}: parquet has 5 rows, provenance says 6"]


def test_corpus_checks_catch_a_jsonl_left_in_staging(full):
    path = af.chunk_paths(COMMENTS, full).staging_jsonl
    path.write_text("{}\n")
    result = cr.corpus_checks(full)
    assert result["problems"] == ["staging .jsonl left behind: staging/arctic_shift/politics/comments-2016-10.jsonl"]


# browser_comparison

def test_browser_comparison_counts_extras_in_the_file_window(full, api):
    result = compare(full, api)
    assert result["problems"] == []
    oct_file = oct_result(result)
    assert oct_file["window_utc"] == ["2016-10-01T23:59:59Z", "2016-10-04T00:00:05Z"]
    assert (oct_file["rows"], oct_file["distinct_ids"], oct_file["corpus_ids_in_window"]) == (3, 2, 3)
    assert (oct_file["missing_from_corpus"], oct_file["extras"], oct_file["extras_rate"]) == (0, 1, 0.5)
    assert oct_file["removed_from_source"] == [] and oct_file["unconfirmed"] == []
    assert api.fake.calls == 0 and api.sleeps == []


def test_browser_comparison_window_spans_two_month_chunks(full, api):
    sep_oct = next(f for f in compare(full, api)["files"]
                   if f["file"] == "r_politics_comments-sep-oct.jsonl")
    assert sep_oct["window_utc"] == ["2016-09-01T00:00:00Z", "2016-10-02T00:00:00Z"]
    assert (sep_oct["distinct_ids"], sep_oct["corpus_ids_in_window"]) == (7, 8)
    assert (sep_oct["missing_from_corpus"], sep_oct["extras"]) == (0, 1)


def test_browser_comparison_posts_file(full, api):
    by_name = {f["file"]: f for f in compare(full, api)["files"]}
    assert by_name["r_politics_posts.jsonl"]["kind"] == "posts"


def test_browser_comparison_missing_id_still_served_is_a_problem(full, api):
    api.fake = FakeArctic(chunk_records(COMMENTS) + [add_missing_id(full)])
    result = compare(full, api)
    oct_file = oct_result(result)
    assert oct_file["missing_from_corpus"] == 1 and oct_file["missing_sample"] == ["zz999"]
    assert (oct_file["corpus_ids_in_window"], oct_file["extras"]) == (3, 1)
    assert oct_file["removed_from_source"] == []
    assert oct_file["unconfirmed"] == [
        {"id": "zz999", "created_utc": "2016-10-02T00:00:00Z", "reason": "still served by the API"}]
    assert result["problems"] == [
        "r_politics_comments.jsonl: 1 browser-tool ids missing from the corpus and not confirmed removed "
        "from the source: zz999 (still served by the API)"]


def test_browser_comparison_missing_id_no_longer_served_is_removed_from_source(full, api):
    add_missing_id(full)
    api.fake = FakeArctic(chunk_records(COMMENTS))
    result = compare(full, api)
    oct_file = oct_result(result)
    assert result["problems"] == []
    assert oct_file["missing_from_corpus"] == 1 and oct_file["missing_sample"] == ["zz999"]
    assert oct_file["removed_from_source"] == [
        {"id": "zz999", "created_utc": "2016-10-02T00:00:00Z", "records_at_second": 1}]
    assert oct_file["unconfirmed"] == []


def test_browser_comparison_queries_each_missing_second_alone_in_time_order(full, api):
    later = make_comment(id="aa111", created=COMMENTS.start + 3 * DAY + 4)
    records = [chunk_records(COMMENTS)[i] for i in (1, 3)] + [later, make_comment(id="zz999", created=MISSING_T)]
    write_browser(full, OCT_FILE, records)
    api.fake = FakeArctic(chunk_records(COMMENTS))
    result = compare(full, api)
    assert [r["id"] for r in oct_result(result)["removed_from_source"]] == ["zz999", "aa111"]
    assert api.fake.requests == [
        (f"{af.BASE_URL}/comments/search",
         {"subreddit": "politics", "after": t - 1, "before": t + 1, "limit": 100, "sort": "asc"})
        for t in (MISSING_T, later["created_utc"])]
    assert api.sleeps == [af.REQUEST_DELAY, af.REQUEST_DELAY]


def test_browser_comparison_queries_posts_for_a_missing_post_id(full, api):
    missing = make_post(id="pp999", created_utc=NOV_POSTS.start + DAY)
    write_browser(full, "r_politics_posts.jsonl", chunk_records(NOV_POSTS) + [missing])
    api.fake = FakeArctic(chunk_records(NOV_POSTS))
    posts = next(f for f in compare(full, api)["files"] if f["file"] == "r_politics_posts.jsonl")
    assert [r["id"] for r in posts["removed_from_source"]] == ["pp999"]
    assert [url for url, _ in api.fake.requests] == [f"{af.BASE_URL}/posts/search"]


def full_page():
    return [make_comment(id=f"f{i:03}", created=MISSING_T) for i in range(100)]


UNCONFIRMED = [
    (lambda missing: chunk_records(COMMENTS) + [missing], "still served by the API"),
    (lambda missing: chunk_records(COMMENTS) + [make_comment(id="yy888", created=MISSING_T)],
     "API ids at that second differ from the corpus (API 2, corpus 1)"),
    (lambda missing: [r for r in chunk_records(COMMENTS) if r["created_utc"] != MISSING_T]
     + [make_comment(id="yy888", created=MISSING_T)],
     "API ids at that second differ from the corpus (API 1, corpus 1)"),
    (lambda missing: full_page(), "page full, cannot confirm"),
    (lambda missing: full_page()[:99] + [missing], "still served by the API"),
    (lambda missing: [r for r in chunk_records(COMMENTS) if r["created_utc"] != MISSING_T],
     "API ids at that second differ from the corpus (API 0, corpus 1)"),
]


@pytest.mark.parametrize("served, reason", UNCONFIRMED)
def test_browser_comparison_unconfirmed_missing_id_is_a_problem(full, api, served, reason):
    api.fake = FakeArctic(served(add_missing_id(full)))
    result = compare(full, api)
    assert oct_result(result)["removed_from_source"] == []
    assert oct_result(result)["unconfirmed"] == [{"id": "zz999", "created_utc": "2016-10-02T00:00:00Z",
                                                  "reason": reason}]
    assert result["problems"] == [
        f"r_politics_comments.jsonl: 1 browser-tool ids missing from the corpus and not confirmed removed "
        f"from the source: zz999 ({reason})"]


def test_browser_comparison_records_sha256_and_bytes_of_all_four(full, api):
    result = compare(full, api)
    raw = full / "raw"
    assert result["superseded"] == [
        {"file": name, "bytes": (raw / name).stat().st_size, "sha256": af.sha256_file(raw / name)}
        for name in cr.SUPERSEDED]
    assert len(result["superseded"]) == 4


def test_browser_comparison_absent_file_is_a_problem(full, api):
    (full / "raw/r_politics_posts.parquet").unlink()
    (full / "raw/r_politics_posts.jsonl").unlink()
    result = compare(full, api)
    assert result["problems"] == ["browser-tool file absent: r_politics_posts.jsonl",
                                  "browser-tool file absent: r_politics_posts.parquet"]
    assert [s["file"] for s in result["superseded"]] == list(cr.SUPERSEDED[:2])


# main and the manifest

def test_main_writes_manifest_on_clean_data(full, capsys, api):
    code, out, result = run_main(full, capsys)
    assert code == 0 and api.fake.calls == 0
    assert result["problems"] == [] and result["manifest"] == "written"
    assert result["verify"]["verified"] == 8
    manifest = (full / "corpus/arctic_shift/MANIFEST.md").read_text(encoding="utf-8")
    assert manifest.startswith("# Arctic Shift corpus manifest\n")
    assert "Reviewed by James: NOT YET." in manifest
    assert "t5_2cneq" in manifest
    for chunk in MONTH_CHUNKS:
        prov = json.loads(af.chunk_paths(chunk, full).provenance.read_text())
        for field in ("raw_sha256", "parquet_sha256", "archive_sha256"):
            assert prov[field] in manifest
    for name in cr.SUPERSEDED:
        assert af.sha256_file(full / "raw" / name) in manifest
    assert "| **total** |  |  |  |  | 40 |  |" in manifest
    assert ("| r_politics_comments.jsonl | comments | 3 | 2 | 2016-10-01T23:59:59Z → 2016-10-04T00:00:05Z "
            "| 3 | 0 | 0 | 1 | 50.00% |") in manifest
    assert "## Removed from the source\n\nNone.\n\n## Superseded files" in manifest
    for text in (manifest, out):
        assert_no_record_values(text)


def test_main_records_an_id_removed_from_the_source_and_writes_the_manifest(full, capsys, api):
    add_missing_id(full)
    api.fake = FakeArctic(chunk_records(COMMENTS))
    code, out, result = run_main(full, capsys)
    assert code == 0 and result["problems"] == [] and result["manifest"] == "written"
    comparison = result["browser_comparison"]
    assert oct_result(comparison)["removed_from_source"] == [
        {"id": "zz999", "created_utc": "2016-10-02T00:00:00Z", "records_at_second": 1}]
    assert api.sleeps == [af.REQUEST_DELAY]
    manifest = (full / "corpus/arctic_shift/MANIFEST.md").read_text(encoding="utf-8")
    section = manifest.split("## Removed from the source\n", 1)[1].split("## Superseded files", 1)[0]
    assert f"On {comparison['checked_utc'][:10]}, each one's second was queried alone" in section
    assert "2026-11-28 entry" in section
    assert "| r_politics_comments.jsonl | zz999 | 2016-10-02T00:00:00Z |" in section
    assert "| 3 | 1 | 1 | 1 | 33.33% |" in manifest
    for text in (manifest, out):
        assert_no_record_values(text)


@pytest.mark.parametrize("served, reason", UNCONFIRMED)
def test_main_writes_no_manifest_for_an_unconfirmed_missing_id(full, capsys, api, served, reason):
    api.fake = FakeArctic(served(add_missing_id(full)))
    code, out, result = run_main(full, capsys)
    assert code == 1 and result["manifest"] == "not written: checks failed"
    assert len(result["problems"]) == 1 and f"zz999 ({reason})" in result["problems"][0]
    assert oct_result(result["browser_comparison"])["unconfirmed"][0]["reason"] == reason
    assert not (full / "corpus/arctic_shift/MANIFEST.md").exists()
    assert_no_record_values(out)


def test_storage_settings_that_differ_are_listed_per_chunk():
    provs = [{"chunk": "a", "level": 19}, {"chunk": "b", "level": 19}, {"chunk": "c", "level": 9}]
    assert cr._by_value(provs, "level") == ["- `level`: `19` in a, b", "- `level`: `9` in c"]
    assert cr._by_value(provs[:2], "level") == ["- `level`: `19` (all chunks)"]


def test_corpus_parquet_reads_only_id_and_created_utc(full, capsys, monkeypatch):
    calls = []

    def spy(path, columns=None, **kw):
        calls.append(columns)
        return pq.read_table(path, columns=columns, **kw)

    monkeypatch.setattr(cr, "pq", SimpleNamespace(read_table=spy))
    assert run_main(full, capsys)[0] == 0
    assert calls and all(columns == ["id", "created_utc"] for columns in calls)


def test_main_never_overwrites_an_existing_manifest(full, capsys):
    path = full / "corpus/arctic_shift/MANIFEST.md"
    path.write_text("James's edited draft\n", encoding="utf-8")
    before = path.read_bytes()
    code, _, result = run_main(full, capsys)
    assert code == 0 and result["manifest"] == "exists, not rewritten"
    assert path.read_bytes() == before


def test_main_is_rerunnable_after_writing_its_files(full, capsys):
    assert run_main(full, capsys)[0] == 0
    code, _, result = run_main(full, capsys)
    assert code == 0 and result["manifest"] == "exists, not rewritten"


def break_browser_file(data_root):
    (data_root / "raw/r_politics_posts.parquet").unlink()
    return "browser-tool file absent: r_politics_posts.parquet"


def leave_staging_jsonl(data_root):
    af.chunk_paths(COMMENTS, data_root).staging_jsonl.write_text("{}\n")
    return "staging .jsonl left behind: staging/arctic_shift/politics/comments-2016-10.jsonl"


def break_provenance_rows(data_root):
    path = af.chunk_paths(POSTS, data_root).provenance
    path.write_text(json.dumps({**json.loads(path.read_text()), "rows": 6}))
    return f"{POSTS.key}: parquet has 5 rows, provenance says 6"


@pytest.mark.parametrize("break_check", [break_browser_file, leave_staging_jsonl, break_provenance_rows])
def test_main_writes_no_manifest_when_a_check_fails(full, capsys, break_check):
    problem = break_check(full)
    code, out, result = run_main(full, capsys)
    assert code == 1
    assert result["problems"] == [problem] and result["manifest"] == "not written: checks failed"
    assert not (full / "corpus/arctic_shift/MANIFEST.md").exists()
    assert (full / "corpus/arctic_shift/daily_counts.csv").exists()
    assert_no_record_values(out)


def test_main_writes_nothing_when_verify_fails(full, capsys):
    path = af.chunk_paths(COMMENTS, full).parquet
    data = bytearray(path.read_bytes())
    data[len(data) // 2] ^= 0xFF
    path.write_bytes(bytes(data))
    code, out, result = run_main(full, capsys)
    assert code == 1 and result["verify"]["ok"] is False
    assert not any(p.exists() for p in report_files(full))
    assert_no_record_values(out)


def test_main_writes_nothing_when_chunks_are_missing(tmp_path, capsys):
    two_done_chunks(tmp_path)
    write_browser_files(tmp_path)
    code, out, result = run_main(tmp_path, capsys)
    assert code == 1 and len(result["verify"]["missing"]) == 6
    assert not any(p.exists() for p in report_files(tmp_path))
    assert_no_record_values(out)


def test_help(capsys):
    assert cr.main(["--help"]) == 0
    assert "--data-root" in capsys.readouterr().out


# verify_corpus and the report files

def test_verify_corpus_expects_report_files_only_at_the_corpus_root(tmp_path):
    comments, _ = two_done_chunks(tmp_path)
    for path in report_files(tmp_path):
        path.write_bytes(b"report")
    assert af.verify_corpus(tmp_path)["ok"] is True
    for name in af.REPORT_FILES:
        (comments.parquet.parent / name).write_bytes(b"stray")
        (tmp_path / "archive/arctic_shift" / name).write_bytes(b"stray")
    result = af.verify_corpus(tmp_path)
    assert result["ok"] is False
    assert result["unexpected_files"] == sorted(
        [f"archive/arctic_shift/{name}" for name in af.REPORT_FILES]
        + [f"corpus/arctic_shift/comments/subreddit=politics/{name}" for name in af.REPORT_FILES])
