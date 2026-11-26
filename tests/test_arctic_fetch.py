import hashlib
import json
import logging
import random
from datetime import datetime, timezone

import pytest
import requests

from fake_arctic import HTML_BODY, TIMEOUT_BODY, VALIDATION_BODY, FakeArctic
from pp import arctic_fetch as af
from pp.arctic_common import SUBREDDITS

POLITICS = SUBREDDITS["politics"]
FAKE_AUTHOR = "fake_author_zq"
FAKE_BODY = "fake body text zq"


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


def rec(rid, ts):
    return {"id": rid, "created_utc": ts, "author": FAKE_AUTHOR, "body": FAKE_BODY}


def utc(*args):
    return int(datetime(*args, tzinfo=timezone.utc).timestamp())


def make_chunk(start=1000, end=2000):
    return af.Chunk("politics/test", "comments", POLITICS, start, end, None)


def read_ids(path):
    return [json.loads(line)["id"] for line in path.read_bytes().splitlines()]


# Step 1: chunks and paths

MONTH_BOUNDS = {
    "2016-09": (1472688000, 1475280000),
    "2016-10": (1475280000, 1477958400),
    "2016-11": (1477958400, 1480550400),
    "2016-12": (1480550400, 1483228800),
}


def test_chunk_keys():
    expected = [f"politics/{k}-{m}" for k in ("comments", "posts") for m in MONTH_BOUNDS]
    assert list(af.CHUNKS) == expected + ["politics/match-test"]


@pytest.mark.parametrize("kind", ["comments", "posts"])
def test_month_bounds_match_the_table_and_tile(kind):
    chunks = [af.CHUNKS[f"politics/{kind}-{m}"] for m in MONTH_BOUNDS]
    for chunk, (month, bounds) in zip(chunks, MONTH_BOUNDS.items()):
        assert (chunk.start, chunk.end) == bounds
        assert (chunk.kind, chunk.sub, chunk.month) == (kind, POLITICS, month)
    for earlier, later in zip(chunks, chunks[1:]):
        assert earlier.end == later.start
    assert chunks[0].start == utc(2016, 9, 1)
    assert chunks[-1].end == utc(2017, 1, 1)


def test_match_test_chunk():
    c = af.CHUNKS["politics/match-test"]
    assert (c.kind, c.sub, c.start, c.end, c.month) == ("comments", POLITICS, 1475280000, 1475366400, None)


def test_chunk_paths_are_all_distinct(tmp_path):
    all_paths = [p for c in af.CHUNKS.values() for p in vars(af.chunk_paths(c, tmp_path)).values()]
    assert len(all_paths) == len(set(all_paths)) == 8 * len(af.CHUNKS)


def test_chunk_paths_layout(tmp_path):
    p = af.chunk_paths(af.CHUNKS["politics/comments-2016-10"], tmp_path)
    staging = tmp_path / "staging/arctic_shift/politics"
    assert p.staging_jsonl == staging / "comments-2016-10.jsonl"
    assert p.checkpoint == staging / "comments-2016-10.ckpt.json"
    assert p.log == staging / "comments-2016-10.log"
    assert p.parquet_tmp == staging / "comments-2016-10.parquet.tmp"
    assert p.archive_tmp == staging / "comments-2016-10.jsonl.zst.tmp"
    assert p.parquet == tmp_path / "corpus/arctic_shift/comments/subreddit=politics/2016-10.parquet"
    assert p.archive == tmp_path / "archive/arctic_shift/politics/comments-2016-10.jsonl.zst"
    assert p.provenance == tmp_path / "corpus/arctic_shift/provenance/politics/comments-2016-10.json"
    assert af.chunk_paths(af.CHUNKS["politics/match-test"], tmp_path).staging_jsonl == staging / "match-test.jsonl"


def test_every_tmp_lives_in_staging(tmp_path):
    for c in af.CHUNKS.values():
        for path in vars(af.chunk_paths(c, tmp_path)).values():
            if path.name.endswith(".tmp"):
                assert path.is_relative_to(tmp_path / "staging")


# Step 2: select_new and advance

def test_tie_mid_page():
    page = [rec("a", 100), rec("b", 100), rec("c", 100), rec("d", 101)]
    new = af.select_new(page, 100, {"a", "b"}, 200)
    assert [r["id"] for r in new] == ["c", "d"]
    assert af.advance(new, 100, {"a", "b"}) == (101, {"d"})


def test_everything_seen():
    assert af.select_new([rec("a", 100), rec("b", 100)], 100, {"a", "b"}, 200) == []


def test_new_records_only_at_cursor():
    new = af.select_new([rec("a", 100), rec("c", 100)], 100, {"a"}, 200)
    assert [r["id"] for r in new] == ["c"]
    assert af.advance(new, 100, {"a"}) == (100, {"a", "c"})


@pytest.mark.parametrize("page", [
    [rec("a", 99)],
    [rec("a", 200)],
    [rec("a", 101), rec("b", 100)],
])
def test_bad_page(page):
    with pytest.raises(af.BadPage):
        af.select_new(page, 100, set(), 200)


# Step 3: rate limits, classification, retries

def test_rate_limit_wait():
    now = 1_790_706_551.0
    assert af.rate_limit_wait({"X-RateLimit-Reset": "49"}, now) == 49
    assert af.rate_limit_wait({"X-RateLimit-Reset-At": "1790706600000"}, now) == pytest.approx(49)
    assert af.rate_limit_wait({}, now) == 60.0
    assert af.rate_limit_wait({"X-RateLimit-Reset-At": "1790706000000"}, now) == 1


def test_backoff():
    assert [af.backoff(n) for n in (1, 2, 3)] == [2.0, 4.0, 8.0]
    assert af.backoff(20) == 300.0


def page_once(fake, limit="auto"):
    return af.get_page(fake, "comments", "politics", 99, 104, limit)


def test_get_page_sends_exact_params_including_sort_asc():
    fake = FakeArctic([rec("a", 100), rec("b", 101)])
    assert [r["id"] for r in page_once(fake)] == ["a", "b"]
    url, params = fake.requests[0]
    assert url == "https://arctic-shift.photon-reddit.com/api/comments/search"
    assert params == {"subreddit": "politics", "after": 99, "before": 104, "limit": "auto", "sort": "asc"}


def test_get_page_posts_endpoint():
    fake = FakeArctic([])
    af.get_page(fake, "posts", "politics", 99, 104, 100)
    assert fake.requests[0][0] == "https://arctic-shift.photon-reddit.com/api/posts/search"


@pytest.mark.parametrize("status", [200, 422, 503])
def test_timeout_body_is_server_timeout_at_any_status(status):
    with pytest.raises(af.ServerTimeout):
        page_once(FakeArctic([], failures={1: (status, TIMEOUT_BODY)}))


@pytest.mark.parametrize("failure", [
    (429, "{}", {"X-RateLimit-Reset": "5"}),
    (429, HTML_BODY),
])
def test_429_is_rate_limited_whatever_the_body(failure):
    with pytest.raises(af.RateLimited):
        page_once(FakeArctic([], failures={1: failure}))


@pytest.mark.parametrize("failure", [
    (503, HTML_BODY),
    (500, '{"data": null}'),
    (502, '{"error": "Bad gateway"}'),
    (503, '{"data": []}'),
    requests.ConnectionError(),
    requests.Timeout(),
    requests.exceptions.ChunkedEncodingError("Connection broken: IncompleteRead"),
    requests.exceptions.ContentDecodingError(),
])
def test_transient(failure):
    with pytest.raises(af.Transient):
        page_once(FakeArctic([], failures={1: failure}))


@pytest.mark.parametrize("failure", [
    (200, '{"data": null}'),
    (200, '{"data": null, "error": "Something else"}'),
    (200, "not json " + FAKE_BODY),
    (200, '{"rows": []}'),
    (400, VALIDATION_BODY),
    (404, '{"error": "Not found"}'),
    (404, '{"data": []}'),
    (422, '{"data": []}'),
])
def test_bad_response(failure):
    with pytest.raises(af.BadResponse) as exc:
        page_once(FakeArctic([], failures={1: failure}))
    assert FAKE_BODY not in str(exc.value)


def test_empty_data_list_is_an_empty_page():
    assert page_once(FakeArctic([])) == []


def retrying(fake, sleeps, limit="auto", **kw):
    return af.get_page_with_retries(fake, "comments", "politics", 99, 104, limit, sleep=sleeps, **kw)


def test_two_503s_then_a_page():
    sleeps = Sleeps()
    fake = FakeArctic([rec("a", 100)], failures={1: (503, HTML_BODY), 2: (503, HTML_BODY)})
    assert [r["id"] for r in retrying(fake, sleeps)] == ["a"]
    assert sleeps == [af.backoff(1), af.backoff(2)]


def test_eight_503s_is_too_many_failures():
    sleeps = Sleeps()
    fake = FakeArctic([rec("a", 100)], failures={n: (503, HTML_BODY) for n in range(1, 9)})
    with pytest.raises(af.TooManyFailures):
        retrying(fake, sleeps)
    assert fake.calls == 8 and len(sleeps) == 7


def test_429_sleeps_the_reset():
    sleeps = Sleeps()
    fake = FakeArctic([rec("a", 100)], failures={1: (429, "{}", {"X-RateLimit-Reset": "30"})})
    retrying(fake, sleeps)
    assert sleeps == [30]


@pytest.mark.parametrize("failure", [(404, "{}"), (400, VALIDATION_BODY), (200, "not json")])
def test_bad_response_is_never_retried(failure):
    sleeps = Sleeps()
    fake = FakeArctic([], failures={1: failure})
    with pytest.raises(af.BadResponse):
        retrying(fake, sleeps)
    assert fake.calls == 1 and sleeps == []


def test_422_timeout_is_retried():
    fake = FakeArctic([rec("a", 100)], failures={1: (422, TIMEOUT_BODY)})
    assert [r["id"] for r in retrying(fake, Sleeps())] == ["a"]


def test_mixed_failures_up_to_eight():
    mixed = [(429, "{}", {"X-RateLimit-Reset": "1"}), (422, TIMEOUT_BODY), (503, HTML_BODY), requests.ConnectionError()]
    fake = FakeArctic([], failures={n: mixed[(n - 1) % 4] for n in range(1, 9)})
    with pytest.raises(af.TooManyFailures):
        retrying(fake, Sleeps(), limit=100)


def test_a_success_resets_the_failure_count():
    failures = {n: (503, HTML_BODY) for n in range(1, 8)}
    failures.update({n: (503, HTML_BODY) for n in range(9, 16)})
    fake = FakeArctic([rec("a", 100)], failures=failures)
    assert len(retrying(fake, Sleeps())) == 1
    assert len(retrying(fake, Sleeps())) == 1
    assert fake.calls == 16


def test_step_down_after_two_timeouts_in_a_row(caplog):
    fake = FakeArctic([rec("a", 100)], failures={
        1: (200, TIMEOUT_BODY), 2: (422, TIMEOUT_BODY), 4: (422, TIMEOUT_BODY), 5: (422, TIMEOUT_BODY),
    })
    with caplog.at_level(logging.INFO, logger=af.LOG.name):
        retrying(fake, Sleeps())
        assert af.stepped_down()
        retrying(fake, Sleeps())
    limits = [p["limit"] for _, p in fake.requests]
    assert limits == ["auto", "auto", 100, 100, 100, 100]
    assert sum("limit auto -> 100" in m for m in caplog.messages) == 1


def test_timeouts_not_in_a_row_do_not_step_down():
    fake = FakeArctic([rec("a", 100)], failures={1: (422, TIMEOUT_BODY), 2: (503, HTML_BODY), 3: (422, TIMEOUT_BODY)})
    retrying(fake, Sleeps())
    assert not af.stepped_down()
    assert fake.requests[-1][1]["limit"] == "auto"


def test_step_down_only_applies_to_auto():
    fake = FakeArctic([rec("a", 100)], failures={1: (422, TIMEOUT_BODY), 2: (422, TIMEOUT_BODY)})
    retrying(fake, Sleeps(), limit=7)
    assert not af.stepped_down()
    assert [p["limit"] for _, p in fake.requests] == [7, 7, 7]


# Step 4: append_page and checkpoint

def make_cp(c, **kw):
    fields = dict(chunk=c.key, start=c.start, end=c.end, cursor_ts=c.start + 5, seen={"x", "y"},
                  bytes_written=10, pages=2, records=3, stage="fetching", stepped_down=False,
                  started_utc="2026-11-26T00:00:00Z", finished_utc=None)
    fields.update(kw)
    return af.Checkpoint(**fields)


def test_checkpoint_round_trip_and_valid_json(tmp_path):
    chunk = make_chunk()
    path = tmp_path / "sub/x.ckpt.json"
    cp = make_cp(chunk)
    af.save_checkpoint(path, cp)
    assert json.loads(path.read_text())["seen"] == ["x", "y"]
    assert af.load_checkpoint(path, chunk) == cp
    assert not list(path.parent.glob("*.tmp"))


def test_missing_checkpoint_loads_none(tmp_path):
    assert af.load_checkpoint(tmp_path / "none.ckpt.json", make_chunk()) is None


@pytest.mark.parametrize("change", [{"start": 999}, {"end": 2001}, {"chunk": "politics/other"}])
def test_load_checkpoint_refuses_mismatch(tmp_path, change):
    chunk = make_chunk()
    path = tmp_path / "x.ckpt.json"
    af.save_checkpoint(path, make_cp(chunk, **change))
    with pytest.raises(ValueError):
        af.load_checkpoint(path, chunk)


def test_load_checkpoint_refuses_a_different_chunk_with_the_same_bounds(tmp_path):
    a = af.CHUNKS["politics/comments-2016-10"]
    b = af.CHUNKS["politics/posts-2016-10"]
    path = tmp_path / "x.ckpt.json"
    af.save_checkpoint(path, make_cp(a))
    with pytest.raises(ValueError):
        af.load_checkpoint(path, b)


def test_checkpoint_temp_is_fsynced_before_replace(tmp_path, monkeypatch):
    events = []
    real_fsync, real_replace = af.os.fsync, af.os.replace
    monkeypatch.setattr(af.os, "fsync", lambda fd: (events.append("fsync"), real_fsync(fd)))
    monkeypatch.setattr(af.os, "replace", lambda a, b: (events.append("replace"), real_replace(a, b)))
    af.save_checkpoint(tmp_path / "x.ckpt.json", make_cp(make_chunk()))
    assert "fsync" in events and events.index("fsync") < events.index("replace")


def test_append_page_returns_size_and_round_trips(tmp_path):
    path = tmp_path / "x.jsonl"
    records = [rec("a", 1), {"id": "b", "created_utc": 2, "body": "naïve ünïcode"}]
    with open(path, "wb") as fh:
        size = af.append_page(fh, records)
        size2 = af.append_page(fh, [rec("c", 3)])
    assert size == len(b"".join(path.read_bytes().splitlines(keepends=True)[:2]))
    assert size2 == path.stat().st_size
    lines = path.read_text(encoding="utf-8").splitlines()
    assert [json.loads(line) for line in lines] == records + [rec("c", 3)]
    assert lines[1] == json.dumps(records[1], ensure_ascii=False, separators=(",", ":"))


# Step 5: fetch_chunk against FakeArctic

def paths_for(chunk, tmp_path):
    return af.chunk_paths(chunk, tmp_path)


def fetch(chunk, tmp_path, fake, limit=7, sleeps=None):
    return af.fetch_chunk(chunk, paths_for(chunk, tmp_path), fake, sleep=sleeps if sleeps is not None else Sleeps(), limit=limit)


def heavy_ties(n, start, seed=1):
    rng = random.Random(seed)
    records, ts = [], start
    while len(records) < n:
        for _ in range(rng.randint(1, 6)):
            records.append(rec(f"r{len(records)}", ts))
        ts += rng.choice([1, 1, 1, 2, 5])
    return records[:n]


def test_ties_at_scale(tmp_path):
    chunk = make_chunk(1000, 10_000)
    records = heavy_ties(2000, 1000)
    rng = random.Random(2)
    rng.shuffle(records)
    summary = fetch(chunk, tmp_path, FakeArctic(records, page_size=7))
    got = read_ids(paths_for(chunk, tmp_path).staging_jsonl)
    assert len(got) == len(set(got)) == 2000
    assert set(got) == {r["id"] for r in records}
    assert summary.records == 2000 and summary.stage == "fetched"


def test_boundaries(tmp_path):
    chunk = make_chunk(1000, 2000)
    records = [rec("before", 999), rec("start", 1000), rec("last", 1999), rec("end", 2000)]
    fetch(chunk, tmp_path, FakeArctic(records, page_size=7))
    assert read_ids(paths_for(chunk, tmp_path).staging_jsonl) == ["start", "last"]


@pytest.mark.parametrize("later", [False, True])
def test_stuck_second_at_limit_7(tmp_path, later):
    chunk = make_chunk(1000, 2000)
    records = [rec(f"s{i}", 1500) for i in range(20)]
    if later:
        records += [rec(f"l{i}", 1600 + i) for i in range(5)]
    fake = FakeArctic(records, page_size=7)
    with pytest.raises(af.StuckSecond):
        fetch(chunk, tmp_path, fake, limit=7)
    assert fake.calls <= 3


def test_full_auto_page_with_nothing_new_is_stuck(tmp_path):
    chunk = make_chunk(1000, 2000)
    fake = FakeArctic([rec(f"s{i}", 1500) for i in range(150)], page_size=100)
    with pytest.raises(af.StuckSecond):
        fetch(chunk, tmp_path, fake, limit="auto")


def test_short_auto_page_with_nothing_new_is_done(tmp_path):
    chunk = make_chunk(1000, 2000)
    fake = FakeArctic([rec(f"s{i}", 1500) for i in range(60)], page_size=100)
    assert fetch(chunk, tmp_path, fake, limit="auto").records == 60


def test_empty_window(tmp_path):
    chunk = make_chunk()
    summary = fetch(chunk, tmp_path, FakeArctic([rec("out", 5000)], page_size=7))
    p = paths_for(chunk, tmp_path)
    assert p.staging_jsonl.read_bytes() == b""
    assert af.load_checkpoint(p.checkpoint, chunk).stage == "fetched"
    assert summary.records == 0


def test_sleeps_one_second_between_requests(tmp_path):
    sleeps = Sleeps()
    records = [rec("a", 1100), rec("b", 1200), rec("c", 1300)]
    fetch(make_chunk(), tmp_path, FakeArctic(records, page_size=2), limit=2, sleeps=sleeps)
    assert sleeps == [af.REQUEST_DELAY] * 2


class Crash(Exception):
    pass


def test_crash_mid_run_then_resume(tmp_path):
    chunk = make_chunk(1000, 10_000)
    records = heavy_ties(200, 1000)
    fake = FakeArctic(records, page_size=7, failures={5: Crash()})
    with pytest.raises(Crash):
        fetch(chunk, tmp_path, fake)
    assert af.load_checkpoint(paths_for(chunk, tmp_path).checkpoint, chunk).pages == 4
    fetch(chunk, tmp_path, fake)
    got = read_ids(paths_for(chunk, tmp_path).staging_jsonl)
    assert sorted(got) == sorted(r["id"] for r in records)


def test_crash_between_append_and_checkpoint(tmp_path, monkeypatch):
    chunk = make_chunk(1000, 10_000)
    records = heavy_ties(200, 1000)
    p = paths_for(chunk, tmp_path)
    real_save = af.save_checkpoint
    saves = []

    def failing_save(path, cp):
        saves.append(cp.pages)
        if len(saves) == 3:
            raise Crash()
        real_save(path, cp)

    monkeypatch.setattr(af, "save_checkpoint", failing_save)
    with pytest.raises(Crash):
        fetch(chunk, tmp_path, FakeArctic(records, page_size=7))
    monkeypatch.setattr(af, "save_checkpoint", real_save)
    assert p.staging_jsonl.stat().st_size > af.load_checkpoint(p.checkpoint, chunk).bytes_written
    fetch(chunk, tmp_path, FakeArctic(records, page_size=7))
    got = read_ids(p.staging_jsonl)
    assert sorted(got) == sorted(r["id"] for r in records)


def test_already_fetched_makes_zero_calls(tmp_path):
    chunk = make_chunk()
    fetch(chunk, tmp_path, FakeArctic([rec("a", 1100)], page_size=7))
    fake = FakeArctic([rec("a", 1100)], page_size=7)
    assert fetch(chunk, tmp_path, fake).stage == "fetched"
    assert fake.calls == 0


def test_no_checkpoint_overwrites_an_existing_file(tmp_path):
    chunk = make_chunk()
    p = paths_for(chunk, tmp_path)
    p.staging_jsonl.parent.mkdir(parents=True)
    p.staging_jsonl.write_bytes(b'{"id":"stale","created_utc":1100}\n')
    fetch(chunk, tmp_path, FakeArctic([rec("a", 1100)], page_size=7))
    assert read_ids(p.staging_jsonl) == ["a"]


def test_short_file_on_resume_raises_and_is_not_touched(tmp_path):
    chunk = make_chunk(1000, 10_000)
    records = heavy_ties(100, 1000)
    p = paths_for(chunk, tmp_path)
    with pytest.raises(Crash):
        fetch(chunk, tmp_path, FakeArctic(records, page_size=7, failures={4: Crash()}))
    with open(p.staging_jsonl, "r+b") as fh:
        fh.truncate(5)
    fake = FakeArctic(records, page_size=7)
    with pytest.raises(RuntimeError):
        fetch(chunk, tmp_path, fake)
    assert p.staging_jsonl.stat().st_size == 5
    assert fake.calls == 0


def test_checkpoint_records_step_down(tmp_path):
    chunk = make_chunk()
    fake = FakeArctic([rec("a", 1100)], page_size=100, failures={1: (422, TIMEOUT_BODY), 2: (422, TIMEOUT_BODY)})
    summary = fetch(chunk, tmp_path, fake, limit="auto")
    assert summary.stepped_down
    assert af.load_checkpoint(paths_for(chunk, tmp_path).checkpoint, chunk).stepped_down


def test_step_down_on_the_request_that_ends_the_chunk_is_recorded(tmp_path):
    chunk = make_chunk()
    fake = FakeArctic([rec("a", 1100)], page_size=100, failures={2: (422, TIMEOUT_BODY), 3: (422, TIMEOUT_BODY)})
    summary = fetch(chunk, tmp_path, fake, limit="auto")
    assert fake.requests[-1][1]["limit"] == 100
    assert summary.stepped_down
    assert af.load_checkpoint(paths_for(chunk, tmp_path).checkpoint, chunk).stepped_down


def test_step_down_in_an_empty_window_is_recorded(tmp_path):
    chunk = make_chunk()
    fake = FakeArctic([], page_size=100, failures={1: (422, TIMEOUT_BODY), 2: (422, TIMEOUT_BODY)})
    assert fetch(chunk, tmp_path, fake, limit="auto").stepped_down


def test_each_page_is_fsynced_before_its_checkpoint(tmp_path, monkeypatch):
    chunk = make_chunk(1000, 10_000)
    p = paths_for(chunk, tmp_path)
    events = []
    real_fsync, real_replace = af.os.fsync, af.os.replace

    def recording_fsync(fd):
        if p.staging_jsonl.exists() and af.os.fstat(fd).st_ino == p.staging_jsonl.stat().st_ino:
            events.append("page")
        real_fsync(fd)

    def recording_replace(src, dst):
        real_replace(src, dst)
        if af.Path(dst) == p.checkpoint:
            events.append("checkpoint")

    monkeypatch.setattr(af.os, "fsync", recording_fsync)
    monkeypatch.setattr(af.os, "replace", recording_replace)
    summary = fetch(chunk, tmp_path, FakeArctic(heavy_ties(50, 1000), page_size=7))
    assert summary.pages > 1
    assert events == ["page", "checkpoint"] * summary.pages + ["checkpoint"]


def test_fetch_logs_never_carry_values(tmp_path, caplog):
    chunk = make_chunk(1000, 10_000)
    fake = FakeArctic(heavy_ties(50, 1000), page_size=7, failures={2: (503, HTML_BODY)})
    with caplog.at_level(logging.DEBUG, logger=af.LOG.name):
        fetch(chunk, tmp_path, fake)
    assert caplog.messages
    assert FAKE_AUTHOR not in caplog.text and FAKE_BODY not in caplog.text


# Step 6: CLI and logging

@pytest.fixture
def cli(tmp_path, monkeypatch):
    fake = FakeArctic([rec("a", 1475280000), rec("b", 1475300000)], page_size=100)
    monkeypatch.setattr(af, "USER_AGENT", "partisan-persistence/0.1 (research; test)")
    monkeypatch.setattr(af, "DATA_ROOT", tmp_path)
    monkeypatch.setattr(af, "make_session", lambda: fake)
    monkeypatch.setattr(af.time, "sleep", Sleeps())
    return fake


def test_help_lists_chunk_keys(capsys):
    assert af.main(["--help"]) == 0
    out = capsys.readouterr().out
    assert all(key in out for key in af.CHUNKS)


def test_unknown_chunk_exits_non_zero(cli):
    assert af.main(["fetch", "politics/nope"]) != 0
    assert cli.calls == 0


def test_session_sends_the_d1_user_agent():
    assert af.make_session().headers["User-Agent"] == "partisan-persistence/0.1 (research; https://github.com/jamessk22)"


def test_fetch_without_out_uses_run_staging_paths(cli, tmp_path):
    chunk = af.CHUNKS["politics/match-test"]
    assert af.main(["fetch", chunk.key]) == 0
    p = af.chunk_paths(chunk, tmp_path)
    assert read_ids(p.staging_jsonl) == ["a", "b"]
    assert af.load_checkpoint(p.checkpoint, chunk).stage == "fetched"
    assert p.log.read_text()


def test_fetch_with_out(cli, tmp_path):
    out = tmp_path / "scratch"
    chunk = af.CHUNKS["politics/match-test"]
    assert af.main(["fetch", chunk.key, "--out", str(out)]) == 0
    assert read_ids(af.chunk_paths(chunk, out).staging_jsonl) == ["a", "b"]
    assert not (tmp_path / "staging").exists()


@pytest.mark.parametrize("argv, expected", [([], "auto"), (["--limit", "auto"], "auto"), (["--limit", "100"], 100)])
def test_limit_flag(cli, argv, expected):
    assert af.main(["fetch", "politics/match-test", *argv]) == 0
    assert {p["limit"] for _, p in cli.requests} == {expected}


def test_limit_flag_rejects_other_values(cli):
    assert af.main(["fetch", "politics/match-test", "--limit", "50"]) != 0
    assert cli.calls == 0


def test_fetch_failure_exits_non_zero(cli):
    cli.failures = {1: (400, VALIDATION_BODY)}
    assert af.main(["fetch", "politics/match-test"]) == 1


def test_setup_logging_writes_utc_iso_to_file_and_stderr(tmp_path, capsys):
    log_path = tmp_path / "a/b.log"
    log = af.setup_logging(log_path)
    log.info("hello page=1")
    for h in log.handlers:
        h.flush()
    line = log_path.read_text().strip()
    assert "hello page=1" in line
    stamp = line.split()[0]
    assert stamp.endswith("Z")
    datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ")
    assert "hello page=1" in capsys.readouterr().err


# Step 7: verify_raw, compare_ids, sha256_file

def write_jsonl(path, records, raw_lines=()):
    lines = [json.dumps(r, ensure_ascii=False, separators=(",", ":")).encode() for r in records]
    lines += list(raw_lines)
    path.write_bytes(b"".join(line + b"\n" for line in lines))
    return path


def raw_cp(path, chunk, records):
    return make_cp(chunk, bytes_written=path.stat().st_size, records=records, stage="fetched")


HOUR = 3600


def test_verify_raw_clean_file(tmp_path):
    chunk = make_chunk(0, 3 * HOUR)
    path = write_jsonl(tmp_path / "x.jsonl", [rec("a", 10), rec("b", 20), rec("c", 2 * HOUR + 5)])
    report = af.verify_raw(path, raw_cp(path, chunk, 3))
    assert report.ok and report.rows == 3 and report.problems == []
    assert report.details["zero_count_hours"] == ["1970-01-01T01:00:00Z"]
    assert report.details["hour_counts"] == {"1970-01-01T00:00:00Z": 2, "1970-01-01T02:00:00Z": 1}
    assert (report.details["min_created_utc"], report.details["max_created_utc"]) == (10, 2 * HOUR + 5)


def test_verify_raw_bad_line_reported_with_line_number(tmp_path):
    chunk = make_chunk(0, HOUR)
    path = write_jsonl(tmp_path / "x.jsonl", [rec("a", 10)], raw_lines=[b'{"id": "b", "body": "' + FAKE_BODY.encode()])
    report = af.verify_raw(path, raw_cp(path, chunk, 1))
    assert not report.ok
    assert any(p.startswith("line 2") for p in report.problems)


def test_verify_raw_size_mismatch(tmp_path):
    chunk = make_chunk(0, HOUR)
    path = write_jsonl(tmp_path / "x.jsonl", [rec("a", 10)])
    cp = raw_cp(path, chunk, 1)
    cp.bytes_written += 1
    assert not af.verify_raw(path, cp).ok


def test_verify_raw_count_mismatch(tmp_path):
    chunk = make_chunk(0, HOUR)
    path = write_jsonl(tmp_path / "x.jsonl", [rec("a", 10)])
    assert not af.verify_raw(path, raw_cp(path, chunk, 2)).ok


def test_verify_raw_duplicate_id(tmp_path):
    chunk = make_chunk(0, HOUR)
    path = write_jsonl(tmp_path / "x.jsonl", [rec("a", 10), rec("a", 11)])
    report = af.verify_raw(path, raw_cp(path, chunk, 2))
    assert not report.ok
    assert any(p.startswith("line 2: id a:") for p in report.problems)


@pytest.mark.parametrize("ts", [HOUR, HOUR + 1, -1])
def test_verify_raw_out_of_bounds(tmp_path, ts):
    chunk = make_chunk(0, HOUR)
    path = write_jsonl(tmp_path / "x.jsonl", [rec("a", 10), rec("b", ts)])
    assert not af.verify_raw(path, raw_cp(path, chunk, 2)).ok


def test_verify_raw_report_carries_no_values(tmp_path):
    chunk = make_chunk(0, HOUR)
    path = write_jsonl(tmp_path / "x.jsonl", [rec("a", 10), rec("a", HOUR + 9)],
                       raw_lines=[b'{"author":"' + FAKE_AUTHOR.encode() + b'"'])
    report = af.verify_raw(path, raw_cp(path, chunk, 9))
    text = " ".join(report.problems)
    assert not report.ok
    assert FAKE_AUTHOR not in text and FAKE_BODY not in text and str(HOUR + 9) not in text


def test_compare_ids(tmp_path):
    a = write_jsonl(tmp_path / "a.jsonl", [rec("both", 10), rec("only_a", 11), rec("a_outside", 500)])
    b = write_jsonl(tmp_path / "b.jsonl", [rec("both", 10), rec("only_b", 12), rec("b_outside", 5)])
    assert af.compare_ids(a, b, 10, 100) == ({"only_a"}, {"only_b"})


def test_sha256_file(tmp_path):
    path = tmp_path / "x.bin"
    path.write_bytes(b"abc" * 100_000)
    assert af.sha256_file(path) == hashlib.sha256(b"abc" * 100_000).hexdigest()
