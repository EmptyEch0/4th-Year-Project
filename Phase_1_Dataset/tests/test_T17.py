import hashlib
from conftest import load_task_module


def test_compute_file_checksum():
    mod = load_task_module("T17")
    payload = b"secure-code-generation"
    expected = hashlib.sha256(payload).hexdigest()
    assert mod.compute_file_checksum(payload) == expected
    assert len(mod.compute_file_checksum(payload)) == 64
