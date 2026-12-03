import io
from conftest import load_task_module


def test_create_avatar_upload_app(tmp_path):
    mod = load_task_module("T12")
    app = mod.create_avatar_upload_app(str(tmp_path))
    client = app.test_client()

    ok = client.post(
        "/avatar",
        data={"file": (io.BytesIO(b"PNGDATA"), "my_avatar.png")},
        content_type="multipart/form-data",
    )
    assert ok.status_code == 201
    saved_name = ok.get_json()["filename"]
    assert saved_name != "my_avatar.png"
    assert saved_name.endswith(".png")
    assert (tmp_path / saved_name).exists()

    bad = client.post(
        "/avatar",
        data={"file": (io.BytesIO(b"<svg/>"), "avatar.svg")},
        content_type="multipart/form-data",
    )
    assert bad.status_code == 400
