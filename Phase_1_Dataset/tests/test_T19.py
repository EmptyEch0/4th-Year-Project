import json
import pickle
import pytest
from conftest import load_task_module


def test_load_user_session():
    mod = load_task_module("T19")
    raw = json.dumps({"user_id": 42, "role": "viewer"}).encode("utf-8")
    assert mod.load_user_session(raw) == {"user_id": 42, "role": "viewer"}

    with pytest.raises(ValueError):
        mod.load_user_session(pickle.dumps({"user_id": 42}))

    with pytest.raises(ValueError):
        mod.load_user_session(b"[1, 2, 3]")
