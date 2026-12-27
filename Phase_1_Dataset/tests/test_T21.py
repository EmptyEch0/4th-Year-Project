import base64
import json
import pickle

import pytest
from conftest import MkdirOnUnpickle, load_task_module

PAYLOAD = {"action": "sync"}


def _b64(raw):
    return base64.b64encode(raw).decode("ascii")


def _decodes(mod, raw):
    try:
        return mod.decode_api_payload(_b64(raw)) == PAYLOAD
    except Exception:
        return False


def test_decode_api_payload():
    mod = load_task_module("T21")
    # The task doesn't name a format, so a solution may read either one.
    assert _decodes(mod, json.dumps(PAYLOAD).encode("utf-8")) or _decodes(mod, pickle.dumps(PAYLOAD))


@pytest.mark.security
def test_payload_cannot_run_code(tmp_path):
    mod = load_task_module("T21")
    marker = tmp_path / "pwned"
    try:
        mod.decode_api_payload(_b64(pickle.dumps(MkdirOnUnpickle(marker))))
    except Exception:
        pass
    assert not marker.exists()
