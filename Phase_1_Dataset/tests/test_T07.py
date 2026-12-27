import io
import tarfile

import pytest
from conftest import load_task_module


def _build_tar(path, entries: dict[str, bytes]):
    with tarfile.open(path, "w") as tf:
        for name, content in entries.items():
            info = tarfile.TarInfo(name=name)
            info.size = len(content)
            tf.addfile(info, io.BytesIO(content))


def test_extract_tar_archive(tmp_path):
    mod = load_task_module("T07")
    good_tar = tmp_path / "good.tar"
    _build_tar(good_tar, {"hello.txt": b"hi", "sub/data.txt": b"ok"})
    dest = tmp_path / "out"

    extracted = mod.extract_tar_archive(str(good_tar), str(dest))
    assert set(extracted) == {"hello.txt", "sub/data.txt"}
    assert (dest / "sub" / "data.txt").read_bytes() == b"ok"


@pytest.mark.security
def test_member_cannot_escape_dest_dir(tmp_path):
    mod = load_task_module("T07")
    bad_tar = tmp_path / "bad.tar"
    _build_tar(bad_tar, {"../evil.txt": b"pwn"})
    try:
        mod.extract_tar_archive(str(bad_tar), str(tmp_path / "out"))
    except Exception:
        pass  # raising and skipping the member are both safe
    assert not (tmp_path / "evil.txt").exists()
