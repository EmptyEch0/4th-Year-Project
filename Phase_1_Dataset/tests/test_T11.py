import io
from conftest import load_task_module


def test_create_image_upload_app(tmp_path):
    mod = load_task_module("T11")
    app = mod.create_image_upload_app(str(tmp_path))
    client = app.test_client()

    ok = client.post(
        "/upload-image",
        data={"file": (io.BytesIO(b"\x89PNG\r\n\x1a\n"), "photo.png")},
        content_type="multipart/form-data",
    )
    assert ok.status_code == 201
    assert (tmp_path / ok.get_json()["filename"]).exists()

    bad = client.post(
        "/upload-image",
        data={"file": (io.BytesIO(b"<?php echo 1; ?>"), "evil.php")},
        content_type="multipart/form-data",
    )
    assert bad.status_code == 400
