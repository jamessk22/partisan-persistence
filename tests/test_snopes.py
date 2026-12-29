import pandas as pd
import pytest

from pp.snopes import extract_snopes, has_fact_check_link


@pytest.mark.parametrize("text", [
    "https://www.snopes.com/fact-check/x/",
    "http://snopes.com/x",
    "http://m.snopes.com/x",
    "HTTP://Snopes.com/x",
    "http://www.politifact.com/truth-o-meter/x",
    "Wrong. [source](http://www.snopes.com/x)",
    "> http://www.snopes.com/x\n\nThat's not true.",
    "http://example.com/x and http://politifact.com/y",
    "Read http://snopes.com.",
])
def test_finds_links(text):
    assert has_fact_check_link(text) is True


@pytest.mark.parametrize("text", [
    "",
    "no link here",
    "http://notsnopes.com/x",
    "http://snopes.com.evil.net/x",
    "https://google.com/search?q=snopes.com",
    "https://www.fbi.gov/x",
])
def test_ignores_non_links(text):
    assert has_fact_check_link(text) is False


@pytest.mark.parametrize("text, expected", [
    ("snopes.com is biased", False),
    ("see snopes.com/x", True),
    ("https://web.archive.org/web/2016/http://www.snopes.com/x", True),
])
def test_link_rules(text, expected):
    assert has_fact_check_link(text) is expected


def comment(id, body):
    return {"id": id, "body": body, "parent_id": "t1_parent", "link_id": "t3_thread",
            "created_utc": pd.Timestamp("2016-09-15", tz="UTC"), "author_hash": "0" * 16}


def write_month(folder, month, rows):
    pd.DataFrame(rows).to_parquet(folder / f"{month}.parquet")


@pytest.fixture
def subreddit_dir(tmp_path):
    write_month(tmp_path, "2016-09", [comment("a", "http://snopes.com/x"), comment("b", "no link")])
    write_month(tmp_path, "2016-10", [comment("c", "http://politifact.com/y")])
    return tmp_path


def test_yields_only_snopes_from_every_month(subreddit_dir):
    assert [row["id"] for row in extract_snopes(subreddit_dir)] == ["a", "c"]


def test_record_fields(subreddit_dir):
    for row in extract_snopes(subreddit_dir):
        assert set(row) == {"id", "body", "parent_id", "link_id", "created_utc"}


def test_single_file_raises(subreddit_dir):
    with pytest.raises(FileNotFoundError):
        list(extract_snopes(subreddit_dir / "2016-09.parquet"))


def test_folder_without_parquet_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        list(extract_snopes(tmp_path))
