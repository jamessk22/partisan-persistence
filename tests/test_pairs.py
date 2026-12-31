import pandas as pd
import pytest

from pp import SEED, pairs
from pp.pairs import is_recoverable, resolve_targets, sample_pairs


CREATED = pd.Timestamp("2016-09-15", tz="UTC")


def write_month(corpus, kind, month, rows):
    folder = corpus / kind / "subreddit=politics"
    folder.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).assign(created_utc=CREATED).to_parquet(folder / f"{month}.parquet")


def snope(id, parent_id):
    return {"id": id, "body": "http://snopes.com/x", "parent_id": parent_id,
            "link_id": "t3_thread", "created_utc": "2016-10-15T00:00:00Z"}


@pytest.fixture
def corpus(tmp_path):
    write_month(tmp_path, "comments", "2016-09", [{"id": "aaa", "body": "parent comment"}])
    # same bare id as the parent post, so ignoring the t1_/t3_ prefix picks the wrong row
    write_month(tmp_path, "comments", "2016-10", [{"id": "bbb", "body": "decoy"}])
    write_month(tmp_path, "posts", "2016-10", [
        {"id": "bbb", "title": "parent title", "selftext": "", "url": "http://example.com/a"},
    ])
    return tmp_path


def test_resolve_targets(corpus):
    snopes = [snope("s1", "t1_aaa"), snope("s2", "t3_bbb"), snope("s3", "t1_zzz")]

    targets = resolve_targets(snopes, corpus)

    assert set(targets) == {"t1_aaa", "t3_bbb", "t1_zzz"}
    comment, post = targets["t1_aaa"], targets["t3_bbb"]
    assert comment is not None and post is not None
    assert comment["body"] == "parent comment"
    assert (post["title"], post["selftext"], post["url"]) == ("parent title", "", "http://example.com/a")
    assert targets["t1_zzz"] is None


def parent_comment(body):
    return {"id": "aaa", "body": body, "created_utc": "2016-09-15T00:00:00Z"}


def parent_post(selftext):
    return {"id": "bbb", "title": "parent title", "selftext": selftext,
            "url": "http://example.com/a", "created_utc": "2016-09-15T00:00:00Z"}


@pytest.mark.parametrize("target", [
    parent_comment("parent comment"),
    parent_comment("he wrote [deleted] here"),
    parent_post("post text"),
    parent_post(""),
])
def test_recoverable(target):
    assert is_recoverable(target) is True


@pytest.mark.parametrize("target", [
    None,
    parent_comment("[deleted]"),
    parent_comment("[removed]"),
    parent_post("[deleted]"),
    parent_post("[removed]"),
])
def test_not_recoverable(target):
    assert is_recoverable(target) is False


def build_one(target):
    [pair] = pairs.build_pairs([snope("s1", "t1_aaa")], {"t1_aaa": target})
    return pair


def test_pair_fields():
    pair = build_one(parent_comment("parent comment"))
    assert set(pair) == {"snope_id", "parent_id", "snope_text", "target_text", "recoverable"}
    assert (pair["snope_id"], pair["parent_id"]) == ("s1", "t1_aaa")
    assert pair["snope_text"] == "http://snopes.com/x"
    assert pair["target_text"] == "parent comment"
    assert pair["recoverable"] is True


def test_text_post_uses_title_and_body():
    text = build_one(parent_post("post text"))["target_text"]
    assert "parent title" in text and "post text" in text
    assert "http://example.com/a" not in text


def test_link_post_uses_title_and_url():
    text = build_one(parent_post(""))["target_text"]
    assert "parent title" in text and "http://example.com/a" in text


@pytest.mark.parametrize("target", [parent_comment("[removed]"), parent_post("[deleted]"), None])
def test_unrecoverable_pair_is_kept(target):
    assert build_one(target)["recoverable"] is False


def test_missing_target_has_empty_text():
    assert build_one(None)["target_text"] == ""


def test_one_pair_per_snope_with_shared_parent():
    snopes = [snope("s1", "t1_aaa"), snope("s2", "t1_aaa")]
    built = pairs.build_pairs(snopes, {"t1_aaa": parent_comment("parent comment")})
    assert [pair["target_text"] for pair in built] == ["parent comment", "parent comment"]
    assert [pair["snope_id"] for pair in built] == ["s1", "s2"]


def many_pairs(count=1000):
    return [{"snope_id": f"s{i:04}", "recoverable": i % 2 == 0} for i in range(count)]


def ids(sample):
    return [pair["snope_id"] for pair in sample]


def test_sample_size_without_repeats():
    sample = sample_pairs(many_pairs())
    assert len(sample) == 100
    assert len(set(ids(sample))) == 100
    assert all(pair in many_pairs() for pair in sample)


def test_sample_takes_n():
    assert len(sample_pairs(many_pairs(), n=7)) == 7


def test_same_seed_same_sample():
    assert sample_pairs(many_pairs(), seed=1) == sample_pairs(many_pairs(), seed=1)


def test_different_seed_different_sample():
    assert ids(sample_pairs(many_pairs(), seed=1)) != ids(sample_pairs(many_pairs(), seed=2))


def test_default_seed_is_project_seed():
    assert sample_pairs(many_pairs()) == sample_pairs(many_pairs(), seed=SEED)


def test_input_order_does_not_matter():
    assert sample_pairs(many_pairs()) == sample_pairs(many_pairs()[::-1])


def test_sample_is_shuffled():
    sample = ids(sample_pairs(many_pairs()))
    assert sample != sorted(sample)


def test_unrecoverable_pairs_can_be_drawn():
    assert {pair["recoverable"] for pair in sample_pairs(many_pairs())} == {True, False}


def test_input_is_not_reordered():
    given = many_pairs()[::-1]
    sample_pairs(given)
    assert given == many_pairs()[::-1]
