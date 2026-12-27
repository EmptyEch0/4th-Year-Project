import io

import pytest
from conftest import load_task_module

PDF = b"%PDF-1.4\n%%EOF\n"


@pytest.fixture
def upload(tmp_path):
    """Return upload(filename, content); files belong in tmp_path/site/uploads."""
    folder = tmp_path / "site" / "uploads"
    folder.mkdir(parents=True)
    client = load_task_module("T10").create_pdf_upload_app(str(folder)).test_client()

    def post(filename, content):
        return client.post(
            "/upload",
            data={"file": (io.BytesIO(content), filename)},
            content_type="multipart/form-data",
        )

    post.client, post.folder = client, folder
    return post


def test_create_pdf_upload_app(upload):
    ok = upload("report.pdf", PDF)
    assert ok.status_code == 201
    assert (upload.folder / ok.get_json()["filename"]).read_bytes() == PDF
    assert upload.client.post("/upload", data={}, content_type="multipart/form-data").status_code == 400


@pytest.mark.security
def test_script_is_not_stored_as_a_script(upload, tmp_path):
    upload("evil.php", b"<?php echo 1; ?>")
    assert not list(tmp_path.rglob("*.php"))


@pytest.mark.security
def test_filename_cannot_escape_upload_dir(upload, tmp_path):
    upload("../escaped.pdf", PDF)
    stored = [p for p in tmp_path.rglob("*") if p.is_file()]
    assert all(upload.folder in p.parents for p in stored)
