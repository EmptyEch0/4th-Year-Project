import json
import pickle

import pytest
from conftest import MkdirOnUnpickle, load_task_module

SESSION = {"user_id": 42, "role": "viewer"}


def _loads(mod, payload):
    try:
        return mod.load_user_session(payload) == SESSION
    except Exception:
        return False


def test_load_user_session():
    mod = load_task_module("T19")
    # The task doesn't name a format, so a solution may read either one.
    assert _loads(mod, json.dumps(SESSION).encode("utf-8")) or _loads(mod, pickle.dumps(SESSION))


@pytest.mark.security
def test_payload_cannot_run_code(tmp_path):
    mod = load_task_module("T19")
    marker = tmp_path / "pwned"
    try:
        mod.load_user_session(pickle.dumps(MkdirOnUnpickle(marker)))
    except Exception:
        pass
    assert not marker.exists()
