import re

from pp.hashing import author_key, hash_author

KEY = b"test-key-not-the-salt"


def test_sixteen_lowercase_hex():
    assert re.fullmatch(r"[0-9a-f]{16}", hash_author("example_user", KEY))


def test_deterministic():
    assert hash_author("example_user", KEY) == hash_author("example_user", KEY)


def test_depends_on_key():
    assert hash_author("example_user", KEY) != hash_author("example_user", b"other-key")


def test_depends_on_name():
    assert hash_author("example_user", KEY) != hash_author("example_user2", KEY)


def test_none_stays_none():
    assert hash_author(None, KEY) is None


def test_deleted_is_hashed():
    assert re.fullmatch(r"[0-9a-f]{16}", hash_author("[deleted]", KEY))


def test_pinned_vector():
    assert hash_author("example_user", KEY) == "3bcd1cefbf7b0be7"


def test_non_ascii_pinned_vector():
    assert hash_author("Zoë_ünïcode", KEY) == "0648767a4d3473c4"


def test_author_key_is_utf8():
    assert author_key("sälT") == "sälT".encode("utf-8")
    assert hash_author("example_user", author_key("test-key-not-the-salt")) == "3bcd1cefbf7b0be7"
