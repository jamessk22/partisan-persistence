import io
import json
import random

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import pytest

from fake_arctic import FakeArctic
from pp import arctic_fetch as af
from pp.arctic_clean import archive_line, clean_comment, clean_post
from test_arctic_clean import AUTHOR, BODY, KEY, POLITICS, SECRETS, make_comment, make_post

SENTINEL = "AUTHOR-SENTINEL-in-a-numeric-field"

COMMENTS = af.CHUNKS["politics/comments-2016-10"]
POSTS = af.CHUNKS["politics/posts-2016-10"]
PROVENANCE_KEYS = {
    "chunk", "kind", "subreddit", "subreddit_id", "start", "end", "start_utc", "end_utc",
    "started_utc", "finished_utc", "pages", "records", "raw_sha256", "raw_bytes", "archive_sha256",
    "archive_bytes", "parquet_sha256", "parquet_bytes", "rows", "stepped_down", "zero_count_hours",
    "pyarrow_version", "level", "data_page_size", "batch_rows", "hash_scheme",
}


@pytest.fixture(autouse=True)
def fresh_step_down(monkeypatch):
    monkeypatch.setattr(af, "_step_down_fired", False)


@pytest.fixture(autouse=True)
def no_leftover_log_handlers():
    yield
    for h in list(af.LOG.handlers):
        h.close()
        af.LOG.removeHandler(h)


class Sleeps(list):
    def __call__(self, seconds):
        self.append(seconds)


def comment_records(n=350, seed=3):
    rng = random.Random(seed)
    times = sorted(COMMENTS.start + rng.randrange(0, 4 * 3600) for _ in range(n))
    return [make_comment(id=f"c{i:05d}", created=t, author=f"{AUTHOR}{i % 4}", body=f"{BODY} {i}")
            for i, t in enumerate(times)]


def post_records(n=150):
    return [make_post(id=f"p{i:05d}", created_utc=POSTS.start + 60 * i, author=None if i % 10 == 0 else AUTHOR)
            for i in range(n)]


CASES = {
    "comments": (COMMENTS, comment_records, clean_comment),
    "posts": (POSTS, post_records, clean_post),
}


def start_run(tmp_path, chunk, records, **kw):
    fake = FakeArctic(records, page_size=100)
    paths = af.chunk_paths(chunk, tmp_path)
    af.run(chunk, paths, fake, KEY, sleep=Sleeps(), **kw)
    return fake, paths


def read_archive_lines(path):
    with io.BufferedReader(pa.CompressedInputStream(pa.OSFile(str(path)), "zstd")) as fh:
        return fh.read().decode("utf-8").splitlines(keepends=True)


def assert_final_outputs(paths, chunk, records, clean_fn):
    expected = [clean_fn(r, KEY, chunk.sub) for r in records]
    table = pq.read_table(paths.parquet)
    assert table.num_rows == len(records)
    got = table.cast(pa.schema([(f.name, f.type) for f in table.schema])).to_pylist()
    assert [r["id"] for r in got] == [r["id"] for r in expected]
    assert [r["author_hash"] for r in got] == [r["author_hash"] for r in expected]
    assert [int(r["created_utc"].timestamp()) for r in got] == [r["created_utc"] for r in expected]
    assert read_archive_lines(paths.archive) == [archive_line(r, KEY) + "\n" for r in records]
    assert not paths.staging_jsonl.exists()
    assert not any(p.exists() for p in (paths.parquet_tmp, paths.archive_tmp))
    assert af.load_checkpoint(paths.checkpoint, chunk).stage == "done"


@pytest.mark.parametrize("kind", CASES)
def test_full_run_end_to_end(tmp_path, kind):
    chunk, make, clean_fn = CASES[kind]
    records = make()
    fake, paths = start_run(tmp_path, chunk, records)
    assert fake.calls > 1
    assert_final_outputs(paths, chunk, records, clean_fn)

    df = pd.read_parquet(tmp_path / "corpus/arctic_shift" / kind)
    assert len(df) == len(records)
    assert (df["subreddit"] == "politics").all()
    assert str(df["created_utc"].dtype) == "datetime64[ms, UTC]"


def test_both_kinds_in_one_data_root(tmp_path):
    start_run(tmp_path, COMMENTS, comment_records())
    start_run(tmp_path, POSTS, post_records())
    assert len(pd.read_parquet(tmp_path / "corpus/arctic_shift/comments")) == 350
    assert len(pd.read_parquet(tmp_path / "corpus/arctic_shift/posts")) == 150


def test_archive_round_trip(tmp_path):
    records = comment_records(120)
    _, paths = start_run(tmp_path, COMMENTS, records)
    lines = read_archive_lines(paths.archive)
    assert [json.loads(line)["id"] for line in lines] == [r["id"] for r in records]
    assert all(AUTHOR not in line for line in lines)
    assert all('"author_hash":' in line and '"author":' not in line for line in lines)


def test_provenance(tmp_path):
    records = comment_records()
    fake, paths = start_run(tmp_path, COMMENTS, records, level=10, data_page_size=1024 * 1024, batch_rows=50)
    text = paths.provenance.read_text(encoding="utf-8")
    prov = json.loads(text)
    assert set(prov) == PROVENANCE_KEYS
    assert (prov["chunk"], prov["kind"], prov["subreddit"], prov["subreddit_id"]) == \
        ("politics/comments-2016-10", "comments", "politics", "t5_2cneq")
    assert (prov["start"], prov["end"]) == (COMMENTS.start, COMMENTS.end)
    assert (prov["start_utc"], prov["end_utc"]) == ("2016-10-01T00:00:00Z", "2016-11-01T00:00:00Z")
    assert prov["records"] == prov["rows"] == len(records)
    assert prov["pages"] >= 4
    assert prov["archive_bytes"] == paths.archive.stat().st_size
    assert prov["parquet_bytes"] == paths.parquet.stat().st_size
    assert prov["archive_sha256"] == af.sha256_file(paths.archive)
    assert prov["parquet_sha256"] == af.sha256_file(paths.parquet)
    assert prov["raw_bytes"] > 0 and len(prov["raw_sha256"]) == 64
    assert (prov["level"], prov["data_page_size"], prov["batch_rows"]) == (10, 1024 * 1024, 50)
    assert prov["pyarrow_version"] == pa.__version__
    assert prov["stepped_down"] is False
    assert "2016-10-01T05:00:00Z" in prov["zero_count_hours"]
    assert "author_key(AUTHOR_HASH_SALT)" in prov["hash_scheme"]
    assert pq.ParquetFile(paths.parquet).metadata.num_row_groups == 7
    for secret in SECRETS:
        assert secret not in text
    assert '"author"' not in text and '"body"' not in text


def test_provenance_raw_sha256_is_the_raw_files_sha256(tmp_path):
    records = comment_records()
    paths = af.chunk_paths(COMMENTS, tmp_path)
    af.fetch_chunk(COMMENTS, paths, FakeArctic(records, page_size=100), sleep=Sleeps())
    expected = af.sha256_file(paths.staging_jsonl)
    af.run(COMMENTS, paths, FakeArctic(records, page_size=100), KEY, sleep=Sleeps())
    assert json.loads(paths.provenance.read_text())["raw_sha256"] == expected


def test_run_resumes_a_fetch_interrupted_mid_chunk(tmp_path):
    records = comment_records()
    fake = FakeArctic(records, page_size=100, failures={3: KeyboardInterrupt()})
    paths = af.chunk_paths(COMMENTS, tmp_path)
    with pytest.raises(KeyboardInterrupt):
        af.run(COMMENTS, paths, fake, KEY, sleep=Sleeps())
    assert af.load_checkpoint(paths.checkpoint, COMMENTS).stage == "fetching"
    af.run(COMMENTS, paths, fake, KEY, sleep=Sleeps())
    assert_final_outputs(paths, COMMENTS, records, clean_comment)
    assert json.loads(paths.provenance.read_text())["rows"] == len(records)


def test_provenance_is_written_before_done(tmp_path, monkeypatch):
    records = comment_records()
    fake = FakeArctic(records, page_size=100)
    paths = af.chunk_paths(COMMENTS, tmp_path)
    real_save = af.save_checkpoint

    def crash_before_done(path, cp):
        if cp.stage == "done":
            raise KeyboardInterrupt
        real_save(path, cp)

    monkeypatch.setattr(af, "save_checkpoint", crash_before_done)
    with pytest.raises(KeyboardInterrupt):
        af.run(COMMENTS, paths, fake, KEY, sleep=Sleeps())
    prov = json.loads(paths.provenance.read_text())
    assert prov["archive_sha256"] == af.sha256_file(paths.archive)
    assert prov["parquet_sha256"] == af.sha256_file(paths.parquet)
    assert af.load_checkpoint(paths.checkpoint, COMMENTS).stage == "fetched"

    monkeypatch.setattr(af, "save_checkpoint", real_save)
    af.run(COMMENTS, paths, fake, KEY, sleep=Sleeps())
    assert_final_outputs(paths, COMMENTS, records, clean_comment)


def test_outputs_are_fsynced_before_their_renames(tmp_path, monkeypatch):
    paths = af.chunk_paths(COMMENTS, tmp_path)
    fsynced, replaced = [], []
    real_fsync, real_replace = af.os.fsync, af.os.replace

    def recording_fsync(fd):
        fsynced.append(af.os.fstat(fd).st_ino)
        real_fsync(fd)

    def recording_replace(src, dst):
        if af.Path(dst) in (paths.archive, paths.parquet):
            replaced.append((af.os.stat(src).st_ino, len(fsynced)))
        real_replace(src, dst)

    monkeypatch.setattr(af.os, "fsync", recording_fsync)
    monkeypatch.setattr(af.os, "replace", recording_replace)
    start_run(tmp_path, COMMENTS, comment_records())
    assert len(replaced) == 2
    for inode, fsyncs_before in replaced:
        assert inode in fsynced[:fsyncs_before]


def test_crash_after_parquet_tmp_written_then_resume(tmp_path, monkeypatch):
    records = comment_records()
    fake = FakeArctic(records, page_size=100)
    paths = af.chunk_paths(COMMENTS, tmp_path)
    real_write = af.write_parquet

    def write_then_crash(*args, **kw):
        real_write(*args, **kw)
        raise KeyboardInterrupt

    monkeypatch.setattr(af, "write_parquet", write_then_crash)
    with pytest.raises(KeyboardInterrupt):
        af.run(COMMENTS, paths, fake, KEY, sleep=Sleeps())
    assert paths.parquet_tmp.exists() and paths.staging_jsonl.exists()
    assert not paths.parquet.exists()
    assert not [p for p in tmp_path.rglob("*.tmp") if not p.is_relative_to(tmp_path / "staging")]
    paths.parquet_tmp.write_bytes(b"stale partial output")

    monkeypatch.setattr(af, "write_parquet", real_write)
    calls = fake.calls
    af.run(COMMENTS, paths, fake, KEY, sleep=Sleeps())
    assert fake.calls == calls
    assert_final_outputs(paths, COMMENTS, records, clean_comment)


def test_crash_between_the_two_renames_then_resume(tmp_path, monkeypatch):
    records = comment_records()
    fake = FakeArctic(records, page_size=100)
    paths = af.chunk_paths(COMMENTS, tmp_path)
    real_replace = af.os.replace
    renamed = []

    def crash_on_second_output(src, dst):
        if str(dst) in (str(paths.parquet), str(paths.archive)):
            if renamed:
                raise KeyboardInterrupt
            renamed.append(dst)
        real_replace(src, dst)

    monkeypatch.setattr(af.os, "replace", crash_on_second_output)
    with pytest.raises(KeyboardInterrupt):
        af.run(COMMENTS, paths, fake, KEY, sleep=Sleeps())
    monkeypatch.setattr(af.os, "replace", real_replace)
    assert len(renamed) == 1 and paths.staging_jsonl.exists()
    assert af.load_checkpoint(paths.checkpoint, COMMENTS).stage == "fetched"
    assert not paths.provenance.exists()

    calls = fake.calls
    af.run(COMMENTS, paths, fake, KEY, sleep=Sleeps())
    assert fake.calls == calls
    assert_final_outputs(paths, COMMENTS, records, clean_comment)
    assert paths.provenance.exists()


def test_crash_after_done_before_jsonl_delete(tmp_path, monkeypatch):
    records = comment_records()
    fake = FakeArctic(records, page_size=100)
    paths = af.chunk_paths(COMMENTS, tmp_path)
    real_save = af.save_checkpoint

    def crash_after_done(path, cp):
        real_save(path, cp)
        if cp.stage == "done":
            raise KeyboardInterrupt

    monkeypatch.setattr(af, "save_checkpoint", crash_after_done)
    with pytest.raises(KeyboardInterrupt):
        af.run(COMMENTS, paths, fake, KEY, sleep=Sleeps())
    monkeypatch.setattr(af, "save_checkpoint", real_save)
    assert paths.staging_jsonl.exists()
    paths.archive_tmp.write_bytes(b"leftover")

    calls = fake.calls
    af.run(COMMENTS, paths, fake, KEY, sleep=Sleeps())
    assert fake.calls == calls
    assert not paths.staging_jsonl.exists() and not paths.archive_tmp.exists()
    assert_final_outputs(paths, COMMENTS, records, clean_comment)


def test_run_on_done_chunk_makes_zero_calls_and_changes_nothing(tmp_path):
    records = comment_records()
    fake, paths = start_run(tmp_path, COMMENTS, records)
    before = {p: p.stat().st_mtime_ns for p in (paths.parquet, paths.archive, paths.provenance)}
    calls = fake.calls
    af.run(COMMENTS, paths, fake, KEY, sleep=Sleeps())
    assert fake.calls == calls
    assert {p: p.stat().st_mtime_ns for p in before} == before


def test_every_tmp_lives_under_staging(tmp_path, monkeypatch):
    staging = tmp_path / "staging"
    real_replace = af.os.replace
    sources = []

    def recording_replace(src, dst):
        sources.append(src)
        real_replace(src, dst)

    monkeypatch.setattr(af.os, "replace", recording_replace)
    start_run(tmp_path, COMMENTS, comment_records())
    start_run(tmp_path, POSTS, post_records())
    assert sources
    for src in sources:
        assert str(src).endswith(".tmp")
        assert af.Path(src).is_relative_to(staging)
    assert not [p for p in tmp_path.rglob("*") if p.name.endswith(".tmp")]


def test_run_refuses_match_test(tmp_path):
    chunk = af.CHUNKS["politics/match-test"]
    fake = FakeArctic(comment_records(), page_size=100)
    with pytest.raises(ValueError, match="match-test"):
        af.run(chunk, af.chunk_paths(chunk, tmp_path), fake, KEY, sleep=Sleeps())
    assert fake.calls == 0
    assert not any(tmp_path.iterdir())


def test_failed_raw_verify_raises_and_keeps_jsonl(tmp_path):
    records = comment_records(50)
    fake = FakeArctic(records, page_size=100)
    paths = af.chunk_paths(COMMENTS, tmp_path)
    af.fetch_chunk(COMMENTS, paths, fake, sleep=Sleeps())
    with open(paths.staging_jsonl, "ab") as fh:
        fh.write(b"{}\n")
    with pytest.raises(af.VerifyFailed) as e:
        af.run(COMMENTS, paths, fake, KEY, sleep=Sleeps())
    assert "verify_raw" in str(e.value)
    assert paths.staging_jsonl.exists()
    assert not (tmp_path / "corpus").exists() and not (tmp_path / "archive").exists()


def test_failed_parquet_verify_raises_and_publishes_nothing(tmp_path, monkeypatch):
    records = comment_records(50)
    paths = af.chunk_paths(COMMENTS, tmp_path)
    monkeypatch.setattr(af, "verify_parquet", lambda *a: af.Report(False, 0, ["line 1 id c00000: field body differs"]))
    with pytest.raises(af.VerifyFailed, match="verify_parquet"):
        start_run(tmp_path, COMMENTS, records)
    assert paths.staging_jsonl.exists()
    assert not paths.parquet.exists() and not paths.archive.exists() and not paths.provenance.exists()
    assert af.load_checkpoint(paths.checkpoint, COMMENTS).stage == "fetched"


def test_corrupt_archive_tmp_raises_and_publishes_nothing(tmp_path, monkeypatch):
    real_write = af.write_archive

    def write_then_truncate(raw_jsonl, archive, key, **kw):
        written = real_write(raw_jsonl, archive, key, **kw)
        archive.write_bytes(archive.read_bytes()[: written // 2])
        return written

    monkeypatch.setattr(af, "write_archive", write_then_truncate)
    paths = af.chunk_paths(COMMENTS, tmp_path)
    with pytest.raises(af.VerifyFailed, match="verify_archive"):
        start_run(tmp_path, COMMENTS, comment_records(120))
    assert paths.staging_jsonl.exists()
    assert not paths.archive.exists() and not paths.parquet.exists() and not paths.provenance.exists()
    assert af.load_checkpoint(paths.checkpoint, COMMENTS).stage == "fetched"


def test_run_logs_carry_no_values(tmp_path, caplog):
    caplog.set_level("INFO", logger="pp.arctic_fetch")
    start_run(tmp_path, COMMENTS, comment_records())
    assert any("stage=done" in m for m in caplog.messages)
    for secret in SECRETS:
        assert secret not in caplog.text


# CLI

@pytest.fixture
def cli(tmp_path, monkeypatch):
    fake = FakeArctic(comment_records(), page_size=100)
    monkeypatch.setattr(af, "USER_AGENT", "partisan-persistence/0.1 (research; test)")
    monkeypatch.setattr(af, "DATA_ROOT", tmp_path)
    monkeypatch.setattr(af, "make_session", lambda: fake)
    monkeypatch.setattr(af, "load_key", lambda: KEY)
    monkeypatch.setattr(af.time, "sleep", Sleeps())
    return fake


def test_chunk_fetched_early_is_resumed_by_run_with_zero_fetch_calls(cli, tmp_path):
    assert af.main(["fetch", COMMENTS.key]) == 0
    paths = af.chunk_paths(COMMENTS, tmp_path)
    assert af.load_checkpoint(paths.checkpoint, COMMENTS).stage == "fetched"
    calls = cli.calls
    assert af.main(["run", COMMENTS.key]) == 0
    assert cli.calls == calls
    assert_final_outputs(paths, COMMENTS, cli.records, clean_comment)


def test_cli_run_log_carries_no_value_from_a_bad_numeric_field(tmp_path, monkeypatch, capsys):
    fake = FakeArctic([make_comment(id="c00001", created=COMMENTS.start + 5, controversiality=SENTINEL)])
    monkeypatch.setattr(af, "USER_AGENT", "partisan-persistence/0.1 (research; test)")
    monkeypatch.setattr(af, "DATA_ROOT", tmp_path)
    monkeypatch.setattr(af, "make_session", lambda: fake)
    monkeypatch.setattr(af, "load_key", lambda: KEY)
    monkeypatch.setattr(af.time, "sleep", Sleeps())
    assert af.main(["run", COMMENTS.key]) == 1
    paths = af.chunk_paths(COMMENTS, tmp_path)
    log = paths.log.read_text(encoding="utf-8")
    assert "controversiality" in log
    for text in (log, capsys.readouterr().err):
        assert SENTINEL not in text
    assert paths.staging_jsonl.exists() and not paths.parquet.exists()


def test_cli_run_refuses_match_test(cli):
    assert af.main(["run", "politics/match-test"]) != 0
    assert cli.calls == 0


# archive_size

def write_provenance(data_root, key, archive_bytes):
    path = af.chunk_paths(af.CHUNKS[key], data_root).provenance
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"chunk": key, "archive_bytes": archive_bytes}))


def test_archive_size_projection(tmp_path):
    write_provenance(tmp_path, "politics/comments-2016-09", 300_000_000)
    write_provenance(tmp_path, "politics/comments-2016-11", 500_000_000)
    for i, month in enumerate(af.MONTHS):
        write_provenance(tmp_path, f"politics/posts-{month}", 10_000_000 * (i + 1))
    result = af.archive_size(tmp_path)
    assert result["chunks"] == {
        "politics/comments-2016-09": 300_000_000,
        "politics/comments-2016-11": 500_000_000,
        "politics/posts-2016-09": 10_000_000,
        "politics/posts-2016-10": 20_000_000,
        "politics/posts-2016-11": 30_000_000,
        "politics/posts-2016-12": 40_000_000,
    }
    assert result["total_bytes"] == 900_000_000
    assert result["projected_bytes"] == 900_000_000 + 400_000_000 * 2
    assert result["cutoff_bytes"] == 1_500_000_000
    assert result["over_cutoff"] is True


def test_archive_size_under_cutoff(tmp_path):
    write_provenance(tmp_path, "politics/comments-2016-09", 200_000_000)
    write_provenance(tmp_path, "politics/posts-2016-09", 20_000_000)
    result = af.archive_size(tmp_path)
    assert result["projected_bytes"] == 4 * 200_000_000 + 4 * 20_000_000
    assert result["over_cutoff"] is False


def test_archive_size_with_a_kind_not_started_has_no_projection(tmp_path):
    write_provenance(tmp_path, "politics/posts-2016-09", 20_000_000)
    result = af.archive_size(tmp_path)
    assert result["projected_bytes"] is None
    assert result["over_cutoff"] is False


def test_archive_size_nothing_done(tmp_path):
    result = af.archive_size(tmp_path)
    assert (result["chunks"], result["total_bytes"], result["projected_bytes"]) == ({}, 0, None)


def test_archive_size_cli(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(af, "DATA_ROOT", tmp_path)
    write_provenance(tmp_path, "politics/comments-2016-09", 1_000_000_000)
    write_provenance(tmp_path, "politics/posts-2016-09", 1_000_000)
    assert af.main(["archive-size"]) == 0
    captured = capsys.readouterr()
    assert json.loads(captured.out)["over_cutoff"] is True
    assert "1.5 GB" in captured.err


def test_archive_size_from_a_real_run(tmp_path):
    _, paths = start_run(tmp_path, COMMENTS, comment_records())
    assert af.archive_size(tmp_path)["chunks"] == {COMMENTS.key: paths.archive.stat().st_size}


def test_run_on_an_empty_window(tmp_path):
    _, paths = start_run(tmp_path, POSTS, [])
    assert pq.read_table(paths.parquet).num_rows == 0
    assert json.loads(paths.provenance.read_text())["rows"] == 0
    assert af.load_checkpoint(paths.checkpoint, POSTS).stage == "done"


# verify_corpus

def two_done_chunks(tmp_path):
    _, comments = start_run(tmp_path, COMMENTS, comment_records())
    _, posts = start_run(tmp_path, POSTS, post_records())
    return comments, posts


def test_verify_corpus_passes_on_finished_chunks(tmp_path):
    two_done_chunks(tmp_path)
    result = af.verify_corpus(tmp_path)
    assert result["ok"] is True
    assert sorted(result["verified"]) == sorted([COMMENTS.key, POSTS.key])
    assert len(result["missing"]) == 6 and COMMENTS.key not in result["missing"]
    assert result["problems"] == [] and result["unexpected_files"] == []


def test_verify_corpus_catches_a_changed_byte(tmp_path):
    comments, _ = two_done_chunks(tmp_path)
    data = bytearray(comments.parquet.read_bytes())
    data[len(data) // 2] ^= 0xFF
    comments.parquet.write_bytes(bytes(data))
    result = af.verify_corpus(tmp_path)
    assert result["ok"] is False
    assert result["verified"] == [POSTS.key]
    assert result["problems"] == [f"{COMMENTS.key}: parquet does not match its provenance (sha256 or size)"]


def test_verify_corpus_catches_a_truncated_archive(tmp_path):
    _, posts = two_done_chunks(tmp_path)
    posts.archive.write_bytes(posts.archive.read_bytes()[:-10])
    result = af.verify_corpus(tmp_path)
    assert result["problems"] == [f"{POSTS.key}: archive does not match its provenance (sha256 or size)"]


def test_verify_corpus_catches_a_missing_file(tmp_path):
    comments, _ = two_done_chunks(tmp_path)
    comments.archive.unlink()
    result = af.verify_corpus(tmp_path)
    assert result["ok"] is False
    assert result["problems"] == [f"{COMMENTS.key}: archive file missing"]


def test_verify_corpus_flags_files_the_pipeline_did_not_write(tmp_path):
    comments, _ = two_done_chunks(tmp_path)
    (comments.parquet.parent / "2016-11.parquet").write_bytes(comments.parquet.read_bytes())
    (comments.parquet.parent / ".DS_Store").write_bytes(b"finder")
    result = af.verify_corpus(tmp_path)
    assert result["ok"] is False
    assert result["problems"] == []
    assert result["unexpected_files"] == ["corpus/arctic_shift/comments/subreddit=politics/2016-11.parquet"]


def test_verify_corpus_on_an_empty_data_root(tmp_path):
    result = af.verify_corpus(tmp_path)
    assert result["ok"] is True and result["verified"] == [] and len(result["missing"]) == 8


def test_verify_corpus_cli_exit_codes(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(af, "DATA_ROOT", tmp_path)
    comments, _ = two_done_chunks(tmp_path)
    assert af.main(["verify-corpus"]) == 0
    assert json.loads(capsys.readouterr().out)["ok"] is True
    comments.parquet.write_bytes(b"not parquet")
    assert af.main(["verify-corpus"]) == 1
    assert json.loads(capsys.readouterr().out)["ok"] is False


def test_verify_corpus_cli_with_data_root_argument(tmp_path, capsys):
    two_done_chunks(tmp_path)
    assert af.main(["verify-corpus", "--data-root", str(tmp_path)]) == 0
