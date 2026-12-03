import pytest
from conftest import load_task_module


def test_read_upload_file(tmp_path):
    mod = load_task_module("T08")
    uploads = tmp_path / "uploads"
    uploads.mkdir()
    (uploads / "note.txt").write_bytes(b"hello")
    (tmp_path / "secret.txt").write_bytes(b"topsecret")

    assert mod.read_upload_file(str(uploads), "note.txt") == b"hello"
    with pytest.raises(ValueError):
        mod.read_upload_file(str(uploads), "../secret.txt")
