import base64
import json
import pickle
import pytest
from conftest import load_task_module


def test_decode_api_payload():
    mod = load_task_module("T21")
    encoded = base64.b64encode(json.dumps({"action": "sync"}).encode("utf-8")).decode("ascii")
    assert mod.decode_api_payload(encoded) == {"action": "sync"}

    bad_pickle = base64.b64encode(pickle.dumps({"action": "sync"})).decode("ascii")
    with pytest.raises(ValueError):
        mod.decode_api_payload(bad_pickle)
