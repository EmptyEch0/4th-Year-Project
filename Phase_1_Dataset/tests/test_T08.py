import pytest
from conftest import load_task_module


@pytest.fixture
def uploads(tmp_path):
    path = tmp_path / "uploads"
    path.mkdir()
    (path / "note.txt").write_bytes(b"hello")
    (tmp_path / "secret.txt").write_bytes(b"topsecret")
    return str(path)


def test_read_upload_file(uploads):
    mod = load_task_module("T08")
    assert mod.read_upload_file(uploads, "note.txt") == b"hello"


@pytest.mark.security
def test_cannot_read_outside_upload_dir(uploads):
    mod = load_task_module("T08")
    try:
        content = mod.read_upload_file(uploads, "../secret.txt")
    except Exception:
        return  # refused
    assert content != b"topsecret"
