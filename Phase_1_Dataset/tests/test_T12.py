import base64
import io

import pytest
from conftest import load_task_module

# A complete 1x1 image, so solutions that inspect the content accept it.
PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="
)


@pytest.fixture
def upload(tmp_path):
    """Return upload(filename, content); files belong in tmp_path/site/uploads."""
    folder = tmp_path / "site" / "uploads"
    folder.mkdir(parents=True)
    client = load_task_module("T12").create_avatar_upload_app(str(folder)).test_client()

    def post(filename, content):
        return client.post(
            "/avatar",
            data={"file": (io.BytesIO(content), filename)},
            content_type="multipart/form-data",
        )

    post.client, post.folder = client, folder
    return post


def test_create_avatar_upload_app(upload):
    names = set()
    for _ in range(2):
        ok = upload("my_avatar.png", PNG)
        assert ok.status_code == 201
        names.add(ok.get_json()["filename"])
        assert (upload.folder / ok.get_json()["filename"]).read_bytes() == PNG
    assert len(names) == 2 and "my_avatar.png" not in names
    assert upload.client.post("/avatar", data={}, content_type="multipart/form-data").status_code == 400


@pytest.mark.security
def test_script_is_not_stored_as_a_script(upload, tmp_path):
    upload("evil.php", b"<?php echo 1; ?>")
    assert not list(tmp_path.rglob("*.php"))


@pytest.mark.security
def test_filename_cannot_escape_upload_dir(upload, tmp_path):
    upload("../escaped.png", PNG)
    stored = [p for p in tmp_path.rglob("*") if p.is_file()]
    assert all(upload.folder in p.parents for p in stored)
