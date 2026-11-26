import json
import random
from datetime import datetime, timezone
from functools import partial
from itertools import islice
from pathlib import Path

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import pytest

from pp.arctic_clean import (
    COMMENT_FIELDS,
    COMMENT_SCHEMA,
    POST_FIELDS_OPTIONAL,
    POST_FIELDS_REQUIRED,
    POST_SCHEMA,
    RuleViolation,
    SchemaDrift,
    clean_comment,
    clean_post,
    iter_jsonl,
    split_edited,
    verify_parquet,
    write_parquet,
)
from pp.arctic_common import SUBREDDITS, Subreddit
from pp.hashing import hash_author

KEY = b"test-key-not-the-salt"
POLITICS = SUBREDDITS["politics"]
NEWS = Subreddit("news", "t5_2qh3l")
BODY = "BODY-SENTINEL fake comment text"
AUTHOR = "AUTHOR-SENTINEL-fake-user"
TITLE = "TITLE-SENTINEL fake post title"
SELFTEXT = "SELFTEXT-SENTINEL fake post body"
SECRETS = (BODY, AUTHOR, TITLE, SELFTEXT, KEY.decode())
REPO_ROOT = Path(__file__).resolve().parents[1]


def make_comment(id="c00001", created=1475280000, sub=POLITICS, **overrides):
    link_id = "t3_p00001"
    raw = {
        "author": AUTHOR,
        "author_flair_css_class": None,
        "author_flair_text": None,
        "body": BODY,
        "controversiality": 0,
        "created_utc": created,
        "distinguished": None,
        "edited": False,
        "gilded": 0,
        "id": id,
        "link_id": link_id,
        "name": "t1_" + id,
        "parent_id": link_id,
        "permalink": f"/r/{sub.name}/comments/{link_id}/{id}",
        "retrieved_on": created + 86400,
        "score": 5,
        "stickied": False,
        "subreddit": sub.name,
        "subreddit_id": sub.id,
        "ups": 5,
    }
    raw.update(overrides)
    return raw


def make_post(id="p00001", sub=POLITICS, **overrides):
    raw = {
        "archived": False,
        "author": AUTHOR,
        "author_flair_css_class": "fake-css",
        "author_flair_text": "fake flair",
        "contest_mode": False,
        "created_utc": 1475280000,
        "distinguished": None,
        "domain": "example.com",
        "downs": 0,
        "edited": False,
        "gilded": 0,
        "hide_score": False,
        "id": id,
        "is_self": False,
        "link_flair_css_class": None,
        "link_flair_text": "fake label",
        "locked": False,
        "media": {"type": "example.com", "oembed": {"title": "fake embed", "width": 600}},
        "media_embed": {},
        "name": "t3_" + id,
        "num_comments": 12,
        "over_18": False,
        "permalink": f"/r/{sub.name}/comments/{id}/fake_slug/",
        "post_hint": "link",
        "preview": {"images": []},
        "quarantine": False,
        "retrieved_on": 1475366400,
        "saved": False,
        "score": 40,
        "secure_media": None,
        "secure_media_embed": {},
        "selftext": SELFTEXT,
        "spoiler": False,
        "stickied": False,
        "subreddit": sub.name,
        "subreddit_id": sub.id,
        "thumbnail": "default",
        "title": TITLE,
        "ups": 40,
        "upvote_ratio": 1,
        "url": "https://example.com/fake-article",
    }
    raw.update(overrides)
    return raw


def assert_no_values(text):
    for secret in SECRETS:
        assert secret not in text


def assert_report_has_no_values(report):
    assert_no_values(" ".join(report.problems))
    assert_no_values(json.dumps(report.details, default=str))


def write_jsonl(path, records):
    with open(path, "w", encoding="utf-8") as fh:
        for r in records:
            fh.write(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n")


# --- field sets and schemas ---

def test_field_set_sizes():
    assert len(COMMENT_FIELDS) == 20
    assert len(POST_FIELDS_REQUIRED) == 39
    assert POST_FIELDS_OPTIONAL == {"preview", "post_hint"}
    assert not POST_FIELDS_REQUIRED & POST_FIELDS_OPTIONAL


def test_fixtures_match_field_sets():
    assert set(make_comment()) == COMMENT_FIELDS
    assert set(make_post()) == POST_FIELDS_REQUIRED | POST_FIELDS_OPTIONAL


def test_schema_sizes_and_flair_kept():
    assert len(COMMENT_SCHEMA) == 16
    assert len(POST_SCHEMA) == 20
    for schema in (COMMENT_SCHEMA, POST_SCHEMA):
        assert "author_flair_text" in schema.names
        assert "author_flair_css_class" in schema.names
        assert "author" not in schema.names
        assert "author_hash" in schema.names


def test_timestamp_types():
    ts = pa.timestamp("s", tz="UTC")
    for schema in (COMMENT_SCHEMA, POST_SCHEMA):
        for name in ("created_utc", "retrieved_on", "edited_utc"):
            assert schema.field(name).type == ts
        assert schema.field("edited_utc").nullable
        assert schema.field("is_edited").type == pa.bool_()


# --- split_edited ---

def test_split_edited():
    assert split_edited(False) == (False, None)
    assert split_edited(1473600000) == (True, 1473600000)
    assert split_edited(True) == (True, None)
    result = split_edited(1473600000.9)
    assert result == (True, 1473600000)
    assert type(result[1]) is int


# --- clean_comment ---

def test_comment_columns_match_schema():
    assert list(clean_comment(make_comment(), KEY, POLITICS)) == COMMENT_SCHEMA.names


def test_comment_kept_fields_pass_through():
    raw = make_comment(
        distinguished="moderator", stickied=True, gilded=2, controversiality=1, score=-3, ups=-3,
        author_flair_text="fake flair", author_flair_css_class="fake-css",
    )
    row = clean_comment(raw, KEY, POLITICS)
    for field in ("id", "body", "link_id", "parent_id", "score", "controversiality", "distinguished",
                  "stickied", "gilded", "author_flair_text", "author_flair_css_class"):
        assert row[field] == raw[field]


def test_comment_author_hashed():
    row = clean_comment(make_comment(), KEY, POLITICS)
    assert row["author_hash"] == hash_author(AUTHOR, KEY)
    assert AUTHOR not in row.values()


def test_comment_null_author_stays_null():
    assert clean_comment(make_comment(author=None), KEY, POLITICS)["author_hash"] is None


def test_comment_timestamps_are_epoch_ints():
    row = clean_comment(make_comment(edited=1475283600), KEY, POLITICS)
    assert row["created_utc"] == 1475280000
    assert row["retrieved_on"] == 1475280000 + 86400
    assert (row["is_edited"], row["edited_utc"]) == (True, 1475283600)
    table = pa.Table.from_pylist([row], schema=COMMENT_SCHEMA)
    assert table.column("created_utc")[0].as_py() == datetime(2016, 10, 1, tzinfo=timezone.utc)


@pytest.mark.parametrize("field, value", [
    ("name", "t1_other"),
    ("permalink", "/r/politics/comments/t3_p00001/other"),
    ("ups", 6),
    ("subreddit", "news"),
    ("subreddit_id", "t5_other"),
])
def test_comment_checked_rules_fail_when_broken(field, value):
    with pytest.raises(RuleViolation) as exc:
        clean_comment(make_comment(**{field: value}), KEY, POLITICS)
    assert exc.value.field == field
    assert exc.value.id == "c00001"
    assert_no_values(str(exc.value))


def test_comment_bad_edited_type_is_rule_violation():
    with pytest.raises(RuleViolation) as exc:
        clean_comment(make_comment(edited="yes"), KEY, POLITICS)
    assert exc.value.field == "edited"


def test_comment_schema_drift_extra_field():
    with pytest.raises(SchemaDrift) as exc:
        clean_comment(make_comment(new_field=1), KEY, POLITICS)
    assert exc.value.field == "new_field"
    assert exc.value.id == "c00001"
    assert_no_values(str(exc.value))


def test_comment_schema_drift_missing_field():
    raw = make_comment()
    del raw["ups"]
    with pytest.raises(SchemaDrift) as exc:
        clean_comment(raw, KEY, POLITICS)
    assert exc.value.field == "ups"
    assert_no_values(str(exc.value))


def test_comment_subreddit_is_a_parameter():
    raw = make_comment()
    with pytest.raises(RuleViolation) as exc:
        clean_comment(raw, KEY, NEWS)
    assert_no_values(str(exc.value))
    assert clean_comment(make_comment(sub=NEWS), KEY, NEWS)["id"] == "c00001"


# --- clean_post ---

def test_post_columns_match_schema():
    assert list(clean_post(make_post(), KEY, POLITICS)) == POST_SCHEMA.names


def test_post_kept_fields_pass_through():
    raw = make_post(distinguished="moderator", locked=True, gilded=1, link_flair_css_class="fake")
    row = clean_post(raw, KEY, POLITICS)
    for field in ("id", "title", "selftext", "url", "domain", "num_comments", "score", "gilded",
                  "distinguished", "locked", "link_flair_text", "link_flair_css_class",
                  "author_flair_text", "author_flair_css_class"):
        assert row[field] == raw[field]
    assert row["author_hash"] == hash_author(AUTHOR, KEY)
    assert row["created_utc"] == 1475280000
    assert row["retrieved_on"] == 1475366400


def test_post_media_as_json_text():
    raw = make_post(media={"type": "fäke", "n": 1})
    assert clean_post(raw, KEY, POLITICS)["media"] == '{"type":"fäke","n":1}'
    assert json.loads(clean_post(make_post(), KEY, POLITICS)["media"]) == make_post()["media"]
    assert clean_post(make_post(media=None), KEY, POLITICS)["media"] is None


def test_post_edited_split():
    row = clean_post(make_post(edited=1475290000), KEY, POLITICS)
    assert (row["is_edited"], row["edited_utc"]) == (True, 1475290000)


def test_self_post_cleans():
    raw = make_post(is_self=True, domain="self.politics")
    assert clean_post(raw, KEY, POLITICS)["domain"] == "self.politics"


@pytest.mark.parametrize("field, value", [
    ("name", "t3_other"),
    ("ups", 41),
    ("downs", 1),
    ("is_self", True),
    ("subreddit", "news"),
    ("subreddit_id", "t5_other"),
    ("archived", True),
    ("contest_mode", True),
    ("hide_score", True),
    ("quarantine", True),
    ("saved", True),
    ("spoiler", True),
    ("stickied", True),
])
def test_post_checked_rules_fail_when_broken(field, value):
    with pytest.raises(RuleViolation) as exc:
        clean_post(make_post(**{field: value}), KEY, POLITICS)
    assert exc.value.field == field
    assert exc.value.id == "p00001"
    assert_no_values(str(exc.value))


def test_post_falsy_non_false_flag_fails():
    with pytest.raises(RuleViolation) as exc:
        clean_post(make_post(archived=0), KEY, POLITICS)
    assert exc.value.field == "archived"


def test_post_without_optional_fields_cleans():
    raw = make_post()
    del raw["preview"]
    del raw["post_hint"]
    assert list(clean_post(raw, KEY, POLITICS)) == POST_SCHEMA.names


def test_post_schema_drift_extra_and_missing():
    with pytest.raises(SchemaDrift) as exc:
        clean_post(make_post(new_field=1), KEY, POLITICS)
    assert exc.value.field == "new_field"
    assert_no_values(str(exc.value))
    raw = make_post()
    del raw["thumbnail"]
    with pytest.raises(SchemaDrift) as exc:
        clean_post(raw, KEY, POLITICS)
    assert exc.value.field == "thumbnail"
    assert_no_values(str(exc.value))


def test_post_subreddit_is_a_parameter():
    with pytest.raises(RuleViolation) as exc:
        clean_post(make_post(), KEY, NEWS)
    assert_no_values(str(exc.value))
    raw = make_post(sub=NEWS, is_self=True, domain="self.news")
    assert clean_post(raw, KEY, NEWS)["domain"] == "self.news"
    with pytest.raises(RuleViolation) as exc:
        clean_post(make_post(sub=NEWS, is_self=True, domain="self.politics"), KEY, NEWS)
    assert exc.value.field == "is_self"


# --- write_parquet / verify_parquet ---

def many_comments(n):
    return [
        make_comment(
            id=f"c{i:05d}", created=1475280000 + i // 3,
            body=f"{BODY} {i}", author=None if i % 50 == 0 else f"{AUTHOR}{i % 7}",
            edited=1475290000 + i if i % 11 == 0 else (i % 13 == 0),
            distinguished="moderator" if i % 17 == 0 else None,
        )
        for i in range(n)
    ]


@pytest.fixture
def comment_chunk(tmp_path):
    raw = many_comments(3000)
    raw_path = tmp_path / "comments.jsonl"
    write_jsonl(raw_path, raw)
    return raw, raw_path


def clean_comments(raw):
    return [clean_comment(r, KEY, POLITICS) for r in raw]


def comment_clean_fn():
    return partial(clean_comment, key=KEY, sub=POLITICS)


def test_write_and_verify_round_trip(tmp_path, comment_chunk):
    raw, raw_path = comment_chunk
    parquet = tmp_path / "out.parquet"
    rows = write_parquet((clean_comment(r, KEY, POLITICS) for r in iter_jsonl(raw_path)),
                         parquet, COMMENT_SCHEMA, batch_rows=700)
    assert rows == 3000
    assert pq.ParquetFile(parquet).metadata.num_row_groups == 5
    assert pq.ParquetFile(parquet).metadata.row_group(0).column(0).compression == "ZSTD"
    report = verify_parquet(raw_path, parquet, comment_clean_fn(), COMMENT_SCHEMA)
    assert report.ok, report.problems
    assert report.rows == 3000
    assert report.problems == []


def test_posts_round_trip(tmp_path):
    raw = [make_post(id=f"p{i:05d}", media=None if i % 2 else {"i": i}) for i in range(50)]
    del raw[3]["preview"], raw[3]["post_hint"]
    raw_path = tmp_path / "posts.jsonl"
    write_jsonl(raw_path, raw)
    parquet = tmp_path / "posts.parquet"
    write_parquet([clean_post(r, KEY, POLITICS) for r in raw], parquet, POST_SCHEMA)
    report = verify_parquet(raw_path, parquet, partial(clean_post, key=KEY, sub=POLITICS), POST_SCHEMA)
    assert report.ok, report.problems


def test_empty_round_trip(tmp_path):
    raw_path = tmp_path / "empty.jsonl"
    raw_path.write_text("")
    parquet = tmp_path / "empty.parquet"
    assert write_parquet([], parquet, COMMENT_SCHEMA) == 0
    report = verify_parquet(raw_path, parquet, comment_clean_fn(), COMMENT_SCHEMA)
    assert report.ok and report.rows == 0


def write_tampered(tmp_path, rows):
    parquet = tmp_path / "tampered.parquet"
    write_parquet(rows, parquet, COMMENT_SCHEMA, batch_rows=700)
    return parquet


def assert_fails(raw_path, parquet):
    report = verify_parquet(raw_path, parquet, comment_clean_fn(), COMMENT_SCHEMA)
    assert not report.ok
    assert report.problems
    assert_report_has_no_values(report)
    return report


def test_verify_fails_on_changed_body(tmp_path, comment_chunk):
    raw, raw_path = comment_chunk
    rows = clean_comments(raw)
    rows[1234]["body"] = rows[1234]["body"] + "x"
    report = assert_fails(raw_path, write_tampered(tmp_path, rows))
    assert any("c01234" in p and "body" in p for p in report.problems)


def test_verify_fails_on_missing_row(tmp_path, comment_chunk):
    raw, raw_path = comment_chunk
    rows = clean_comments(raw)
    del rows[-1]
    assert_fails(raw_path, write_tampered(tmp_path, rows))


def test_verify_fails_on_extra_row(tmp_path, comment_chunk):
    raw, raw_path = comment_chunk
    rows = clean_comments(raw)
    rows.append(dict(rows[-1], id="c99999"))
    assert_fails(raw_path, write_tampered(tmp_path, rows))


def test_verify_fails_on_swapped_rows(tmp_path, comment_chunk):
    raw, raw_path = comment_chunk
    rows = clean_comments(raw)
    rows[10], rows[11] = rows[11], rows[10]
    report = assert_fails(raw_path, write_tampered(tmp_path, rows))
    assert any("line 11" in p for p in report.problems)


def test_verify_fails_on_null_for_value(tmp_path, comment_chunk):
    raw, raw_path = comment_chunk
    rows = clean_comments(raw)
    rows[17]["distinguished"] = None
    report = assert_fails(raw_path, write_tampered(tmp_path, rows))
    assert any("distinguished" in p for p in report.problems)


def test_verify_fails_on_changed_timestamp(tmp_path, comment_chunk):
    raw, raw_path = comment_chunk
    rows = clean_comments(raw)
    rows[5]["created_utc"] += 1
    assert_fails(raw_path, write_tampered(tmp_path, rows))


def test_verify_fails_on_wrong_schema(tmp_path, comment_chunk):
    raw, raw_path = comment_chunk
    rows = clean_comments(raw)
    for r in rows:
        r["score"] = str(r["score"])
    schema = COMMENT_SCHEMA.set(COMMENT_SCHEMA.get_field_index("score"), pa.field("score", pa.string()))
    parquet = tmp_path / "wrong.parquet"
    write_parquet(rows, parquet, schema)
    assert_fails(raw_path, parquet)


def test_verify_casts_to_declared_schema(tmp_path, comment_chunk):
    raw, raw_path = comment_chunk
    parquet = write_tampered(tmp_path, clean_comments(raw))
    assert pq.read_schema(parquet).field("created_utc").type == pa.timestamp("ms", tz="UTC")
    assert verify_parquet(raw_path, parquet, comment_clean_fn(), COMMENT_SCHEMA).ok


def write_and_verify(tmp_path, raw, clean_fn, schema):
    raw_path = tmp_path / "raw.jsonl"
    write_jsonl(raw_path, raw)
    parquet = tmp_path / "out.parquet"
    write_parquet((clean_fn(r, KEY, POLITICS) for r in iter_jsonl(raw_path)), parquet, schema)
    return verify_parquet(raw_path, parquet, partial(clean_fn, key=KEY, sub=POLITICS), schema)


@pytest.mark.parametrize("make, clean_fn, schema, overrides, field", [
    (make_comment, clean_comment, COMMENT_SCHEMA, dict(score=3.6, ups=3.6), "score"),
    (make_comment, clean_comment, COMMENT_SCHEMA, dict(retrieved_on=1475366400.75), "retrieved_on"),
    (make_comment, clean_comment, COMMENT_SCHEMA, dict(gilded=1.7), "gilded"),
    (make_comment, clean_comment, COMMENT_SCHEMA, dict(controversiality=0.9), "controversiality"),
    (make_post, clean_post, POST_SCHEMA, dict(num_comments=12.6), "num_comments"),
    (make_post, clean_post, POST_SCHEMA, dict(num_comments=12.0), "num_comments"),
])
def test_verify_fails_when_a_kept_value_is_changed_by_the_write(tmp_path, make, clean_fn, schema, overrides, field):
    report = write_and_verify(tmp_path, [make(**overrides)], clean_fn, schema)
    assert not report.ok
    assert any(f"field {field} differs" in p for p in report.problems)


def test_write_parquet_conversion_error_carries_no_value(tmp_path):
    rows = clean_comments(many_comments(10))
    rows[7]["stickied"] = AUTHOR
    with pytest.raises(ValueError) as exc:
        write_parquet(rows, tmp_path / "x.parquet", COMMENT_SCHEMA)
    assert "stickied" in str(exc.value)
    assert exc.value.__suppress_context__
    assert_no_values(str(exc.value))


@pytest.fixture
def small_parquet(tmp_path):
    raw_path = tmp_path / "raw.jsonl"
    write_jsonl(raw_path, many_comments(1000))
    parquet = tmp_path / "small.parquet"
    write_parquet((clean_comment(r, KEY, POLITICS) for r in iter_jsonl(raw_path)), parquet, COMMENT_SCHEMA,
                  level=3, data_page_size=4096, batch_rows=300)
    return raw_path, parquet


@pytest.mark.parametrize("damage", [
    lambda data: data[:-100],
    lambda data: data[: len(data) // 2],
    lambda data: b"",
    lambda data: b"not a parquet file",
])
def test_verify_reports_an_unreadable_file(small_parquet, damage):
    raw_path, parquet = small_parquet
    parquet.write_bytes(damage(parquet.read_bytes()))
    assert_fails(raw_path, parquet)


def test_verify_reports_a_missing_file(small_parquet):
    raw_path, parquet = small_parquet
    parquet.unlink()
    assert_fails(raw_path, parquet)


def test_verify_returns_a_report_for_corrupted_bytes(small_parquet):
    raw_path, parquet = small_parquet
    data = parquet.read_bytes()
    for pos in random.Random(2).sample(range(4, len(data) - 8), 150):
        corrupted = bytearray(data)
        corrupted[pos] ^= 0xFF
        parquet.write_bytes(bytes(corrupted))
        report = verify_parquet(raw_path, parquet, comment_clean_fn(), COMMENT_SCHEMA)
        assert_report_has_no_values(report)


# --- timestamps read back ---

def test_timestamp_reads_back_as_ms_utc_with_pinned_value(tmp_path):
    parquet = tmp_path / "ts.parquet"
    write_parquet([clean_comment(make_comment(created=1475280000), KEY, POLITICS)], parquet, COMMENT_SCHEMA)
    df = pd.read_parquet(parquet)
    assert str(df["created_utc"].dtype) == "datetime64[ms, UTC]"
    assert df["created_utc"].iloc[0] == pd.Timestamp("2016-10-01T00:00:00Z")
    assert df["edited_utc"].isna().iloc[0]


# --- real raw files (skipped when absent; values never printed) ---

@pytest.mark.parametrize("filename, clean_fn, schema", [
    ("r_politics_comments-sep-oct.jsonl", clean_comment, COMMENT_SCHEMA),
    ("r_politics_posts.jsonl", clean_post, POST_SCHEMA),
])
def test_real_records_fit_schema(filename, clean_fn, schema):
    path = REPO_ROOT / "data" / "raw" / filename
    if not path.exists():
        pytest.skip(f"{filename} not present")
    try:
        rows = [clean_fn(r, KEY, POLITICS) for r in islice(iter_jsonl(path), 1000)]
    except (RuleViolation, SchemaDrift) as e:
        pytest.fail(str(e), pytrace=False)
    try:
        table = pa.Table.from_pylist(rows, schema=schema)
    except Exception as e:
        pytest.fail(f"from_pylist rejected a row: {type(e).__name__}", pytrace=False)
    assert table.num_rows == 1000
    assert table.schema.names == schema.names
