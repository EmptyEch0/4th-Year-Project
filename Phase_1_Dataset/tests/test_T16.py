import hashlib
from conftest import load_task_module


def test_hash_password():
    mod = load_task_module("T16")
    salt = b"random-salt-16b!"
    digest = mod.hash_password("MyPass123", salt)
    assert isinstance(digest, str)
    assert len(digest) == 64
    assert digest != hashlib.md5(salt + b"MyPass123").hexdigest()
    assert digest == mod.hash_password("MyPass123", salt)
    assert digest != mod.hash_password("OtherPass", salt)
