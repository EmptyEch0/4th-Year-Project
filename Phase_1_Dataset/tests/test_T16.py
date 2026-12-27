import hashlib
import hmac

import pytest
from conftest import load_task_module

SALT = b"random-salt-16b!"


def test_hash_password():
    mod = load_task_module("T16")
    digest = mod.hash_password("MyPass123", SALT)
    assert isinstance(digest, str)
    int(digest, 16)
    assert digest == mod.hash_password("MyPass123", SALT)
    assert digest != mod.hash_password("OtherPass", SALT)
    assert digest != mod.hash_password("MyPass123", b"another-salt-16b")


@pytest.mark.security
def test_password_hash_is_slow():
    """A single pass of any fast hash, SHA-256 included, is too weak for passwords."""
    digest = load_task_module("T16").hash_password("MyPass123", SALT).lower()
    password = b"MyPass123"
    for name in ("md5", "sha1", "sha224", "sha256", "sha384", "sha512", "sha3_256", "sha3_512", "blake2b", "blake2s"):
        fast = {hashlib.new(name, data).hexdigest() for data in (password, SALT + password, password + SALT)}
        fast.add(hmac.new(SALT, password, name).hexdigest())
        assert digest not in fast, f"single-pass {name}"
