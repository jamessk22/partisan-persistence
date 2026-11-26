import io
import json

import pyarrow as pa

from pp.arctic_clean import archive_line, verify_archive, write_archive
from pp.hashing import hash_author

KEY = b"test-key-not-the-salt"
BODY = "BODY-SENTINEL fake comment text"
AUTHOR = "AUTHOR-SENTINEL-fake-user"


def make_raw(i, **overrides):
    raw = {
        "id": f"c{i:05d}",
        "body": f"{BODY} {i} ünïcode",
        "author": f"{AUTHOR}{i % 5}",
        "created_utc": 1475280000 + i,
        "stickied": False,
        "edited": False,
        "score": i % 9,
    }
    raw.update(overrides)
    return raw


def d6(record):
    return json.dumps(record, ensure_ascii=False, separators=(",", ":"))


def write_raw(path, records):
    path.write_text("".join(d6(r) + "\n" for r in records), encoding="utf-8")


def read_archive(path):
    with io.BufferedReader(pa.CompressedInputStream(pa.OSFile(str(path)), "zstd")) as fh:
        return fh.read()


def write_frames(path, lines, per_frame):
    codec = pa.Codec("zstd", compression_level=3)
    frames = []
    for start in range(0, len(lines), per_frame):
        frames.append(codec.compress("".join(lines[start:start + per_frame]).encode("utf-8"), asbytes=True))
    path.write_bytes(b"".join(frames))
    return frames


def expected_lines(records):
    return [archive_line(r, KEY) + "\n" for r in records]


def assert_no_values(report):
    text = " ".join(report.problems) + json.dumps(report.details, default=str)
    for secret in (BODY, AUTHOR, KEY.decode()):
        assert secret not in text


def assert_fails(raw_path, archive):
    report = verify_archive(raw_path, archive, KEY)
    assert not report.ok
    assert report.problems
    assert_no_values(report)
    return report


# --- archive_line ---

def test_archive_line_renames_author_in_place():
    raw = make_raw(1)
    line = archive_line(raw, KEY)
    out = json.loads(line)
    assert list(out) == ["id", "body", "author_hash", "created_utc", "stickied", "edited", "score"]
    assert out["author_hash"] == hash_author(raw["author"], KEY)
    assert AUTHOR not in line
    assert {k: v for k, v in out.items() if k != "author_hash"} == {k: v for k, v in raw.items() if k != "author"}


def test_archive_line_is_d6():
    raw = make_raw(2)
    expected = {("author_hash" if k == "author" else k): v for k, v in raw.items()}
    expected["author_hash"] = hash_author(raw["author"], KEY)
    assert archive_line(raw, KEY) == d6(expected)
    assert "ü" in archive_line(raw, KEY)


def test_archive_line_null_author():
    out = json.loads(archive_line(make_raw(3, author=None), KEY))
    assert "author" not in out
    assert out["author_hash"] is None


def test_archive_line_does_not_mutate_raw():
    raw = make_raw(4)
    archive_line(raw, KEY)
    assert raw["author"].startswith(AUTHOR)


# --- write_archive / verify_archive ---

def make_chunk(tmp_path, n=2000):
    records = [make_raw(i) for i in range(n)]
    records[7]["author"] = None
    raw_path = tmp_path / "raw.jsonl"
    write_raw(raw_path, records)
    return records, raw_path


def test_round_trip(tmp_path):
    records, raw_path = make_chunk(tmp_path)
    archive = tmp_path / "out.jsonl.zst"
    written = write_archive(raw_path, archive, KEY, chunk_bytes=10_000)
    assert written == archive.stat().st_size > 0
    assert read_archive(archive).decode("utf-8") == "".join(expected_lines(records))
    report = verify_archive(raw_path, archive, KEY)
    assert report.ok, report.problems
    assert report.rows == 2000
    assert_no_values(report)


def test_round_trip_writes_several_frames(tmp_path):
    records, raw_path = make_chunk(tmp_path)
    one = tmp_path / "one.jsonl.zst"
    many = tmp_path / "many.jsonl.zst"
    write_archive(raw_path, one, KEY)
    write_archive(raw_path, many, KEY, chunk_bytes=10_000)
    assert read_archive(one) == read_archive(many)
    assert many.stat().st_size > one.stat().st_size


def test_null_author_archived_as_null_hash(tmp_path):
    records, raw_path = make_chunk(tmp_path, n=10)
    archive = tmp_path / "out.jsonl.zst"
    write_archive(raw_path, archive, KEY)
    lines = read_archive(archive).decode("utf-8").splitlines()
    assert json.loads(lines[7])["author_hash"] is None
    assert "author" not in json.loads(lines[7])


def test_no_author_text_in_archive(tmp_path):
    _, raw_path = make_chunk(tmp_path, n=100)
    archive = tmp_path / "out.jsonl.zst"
    write_archive(raw_path, archive, KEY)
    assert AUTHOR not in read_archive(archive).decode("utf-8")


def test_empty_round_trip(tmp_path):
    raw_path = tmp_path / "raw.jsonl"
    raw_path.write_text("")
    archive = tmp_path / "out.jsonl.zst"
    assert write_archive(raw_path, archive, KEY) == 0
    report = verify_archive(raw_path, archive, KEY)
    assert report.ok and report.rows == 0


def test_verify_fails_on_changed_field(tmp_path):
    records, raw_path = make_chunk(tmp_path, n=50)
    lines = expected_lines(records)
    lines[20] = archive_line(dict(records[20], score=99), KEY) + "\n"
    archive = tmp_path / "bad.jsonl.zst"
    write_frames(archive, lines, per_frame=10)
    report = assert_fails(raw_path, archive)
    assert any("line 21" in p and "c00020" in p for p in report.problems)


def test_verify_fails_on_true_to_one(tmp_path):
    records, raw_path = make_chunk(tmp_path, n=50)
    records[5]["stickied"] = True
    write_raw(raw_path, records)
    lines = expected_lines(records)
    lines[5] = archive_line(dict(records[5], stickied=1), KEY) + "\n"
    assert json.loads(lines[5]) == json.loads(expected_lines(records)[5])
    archive = tmp_path / "bad.jsonl.zst"
    write_frames(archive, lines, per_frame=10)
    assert_fails(raw_path, archive)


def test_verify_fails_on_key_order(tmp_path):
    records, raw_path = make_chunk(tmp_path, n=50)
    lines = expected_lines(records)
    reordered = dict(reversed(list(json.loads(lines[3]).items())))
    lines[3] = d6(reordered) + "\n"
    archive = tmp_path / "bad.jsonl.zst"
    write_frames(archive, lines, per_frame=10)
    assert_fails(raw_path, archive)


def test_verify_fails_on_missing_line(tmp_path):
    records, raw_path = make_chunk(tmp_path, n=50)
    lines = expected_lines(records)
    del lines[30]
    archive = tmp_path / "bad.jsonl.zst"
    write_frames(archive, lines, per_frame=10)
    assert_fails(raw_path, archive)


def test_verify_fails_on_missing_last_line(tmp_path):
    records, raw_path = make_chunk(tmp_path, n=50)
    archive = tmp_path / "bad.jsonl.zst"
    write_frames(archive, expected_lines(records)[:-1], per_frame=10)
    assert_fails(raw_path, archive)


def test_verify_fails_on_extra_line(tmp_path):
    records, raw_path = make_chunk(tmp_path, n=50)
    archive = tmp_path / "bad.jsonl.zst"
    write_frames(archive, expected_lines(records) + expected_lines([make_raw(999)]), per_frame=10)
    assert_fails(raw_path, archive)


def test_verify_fails_on_swapped_lines(tmp_path):
    records, raw_path = make_chunk(tmp_path, n=50)
    lines = expected_lines(records)
    lines[12], lines[13] = lines[13], lines[12]
    archive = tmp_path / "bad.jsonl.zst"
    write_frames(archive, lines, per_frame=10)
    report = assert_fails(raw_path, archive)
    assert any("line 13" in p for p in report.problems)


def test_verify_fails_on_truncated_stream(tmp_path):
    _, raw_path = make_chunk(tmp_path)
    archive = tmp_path / "out.jsonl.zst"
    write_archive(raw_path, archive, KEY, chunk_bytes=10_000)
    data = archive.read_bytes()
    archive.write_bytes(data[:-25])
    assert_fails(raw_path, archive)


def test_verify_fails_on_dropped_final_frame(tmp_path):
    records, raw_path = make_chunk(tmp_path, n=50)
    archive = tmp_path / "bad.jsonl.zst"
    frames = write_frames(archive, expected_lines(records), per_frame=10)
    archive.write_bytes(b"".join(frames[:-1]))
    report = assert_fails(raw_path, archive)
    assert report.rows == 40


def test_verify_fails_with_wrong_key(tmp_path):
    _, raw_path = make_chunk(tmp_path, n=50)
    archive = tmp_path / "out.jsonl.zst"
    write_archive(raw_path, archive, b"other-key")
    assert_fails(raw_path, archive)
