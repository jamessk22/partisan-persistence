import pytest
import requests

from fake_arctic import HTML_BODY, TIMEOUT_BODY, FakeArctic

URL = "https://example.invalid/api/comments/search"


def rec(rid, ts):
    return {"id": rid, "created_utc": ts}


def params(after, before, limit="auto", sort="asc"):
    p = {"subreddit": "politics", "after": after, "before": before, "limit": limit}
    if sort is not None:
        p["sort"] = sort
    return p


def ids(resp):
    return [r["id"] for r in resp.json()["data"]]


RECORDS = [rec("a", 100), rec("b", 101), rec("c", 102), rec("d", 102), rec("e", 103)]


def test_body_is_data_list_with_status_200():
    resp = FakeArctic(RECORDS).get(URL, params=params(99, 104))
    assert resp.status_code == 200
    assert list(resp.json()) == ["data"]
    assert ids(resp) == ["a", "b", "c", "d", "e"]


def test_after_and_before_are_exclusive():
    assert ids(FakeArctic(RECORDS).get(URL, params=params(100, 103))) == ["b", "c", "d"]


def test_descending_when_sort_is_absent():
    assert ids(FakeArctic(RECORDS).get(URL, params=params(99, 104, sort=None))) == ["e", "d", "c", "b", "a"]


def test_limit_is_min_of_limit_and_page_size():
    assert ids(FakeArctic(RECORDS, page_size=3).get(URL, params=params(99, 104, limit=2))) == ["a", "b"]
    assert ids(FakeArctic(RECORDS, page_size=3).get(URL, params=params(99, 104, limit=50))) == ["a", "b", "c"]


def test_auto_limit_returns_page_size():
    assert ids(FakeArctic(RECORDS, page_size=4).get(URL, params=params(99, 104))) == ["a", "b", "c", "d"]


def test_float_after_is_a_400_validation_error():
    resp = FakeArctic(RECORDS).get(URL, params=params(99.0, 104))
    assert resp.status_code == 400
    assert "error" in resp.json()


def test_records_and_counts_calls():
    fake = FakeArctic(RECORDS)
    fake.get(URL, params=params(99, 104))
    fake.get(URL, params=params(100, 104))
    assert fake.calls == 2
    assert fake.requests[1] == (URL, params(100, 104))


def test_injected_status_body_pairs_by_call_number():
    fake = FakeArctic(RECORDS, failures={
        1: (422, TIMEOUT_BODY),
        2: (503, HTML_BODY),
        3: (429, "{}", {"X-RateLimit-Reset": "30"}),
        5: (200, "not json"),
    })
    first = fake.get(URL, params=params(99, 104))
    assert first.status_code == 422 and first.json()["error"].startswith("Timeout")
    assert fake.get(URL, params=params(99, 104)).text == HTML_BODY
    assert fake.get(URL, params=params(99, 104)).headers == {"X-RateLimit-Reset": "30"}
    assert fake.get(URL, params=params(99, 104)).status_code == 200
    with pytest.raises(ValueError):
        fake.get(URL, params=params(99, 104)).json()
    assert ids(fake.get(URL, params=params(99, 104))) == ["a", "b", "c", "d", "e"]


def test_injected_exception_by_call_number():
    fake = FakeArctic(RECORDS, failures={2: requests.ConnectionError()})
    fake.get(URL, params=params(99, 104))
    with pytest.raises(requests.ConnectionError):
        fake.get(URL, params=params(99, 104))
    assert fake.calls == 2
