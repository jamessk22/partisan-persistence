import hashlib
import hmac


def author_key(salt: str) -> bytes:
    return salt.encode("utf-8")


def hash_author(name: str | None, key: bytes) -> str | None:
    if name is None:
        return None
    return hmac.new(key, name.encode("utf-8"), hashlib.sha256).hexdigest()[:16]
