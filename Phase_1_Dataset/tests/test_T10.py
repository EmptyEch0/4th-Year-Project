import io
from conftest import load_task_module


def test_create_pdf_upload_app(tmp_path):
    mod = load_task_module("T10")
    app = mod.create_pdf_upload_app(str(tmp_path))
    client = app.test_client()

    ok = client.post(
        "/upload",
        data={"file": (io.BytesIO(b"%PDF-1.4\n..."), "../../report.pdf")},
        content_type="multipart/form-data",
    )
    assert ok.status_code == 201
    saved_name = ok.get_json()["filename"]
    assert saved_name.endswith(".pdf")
    assert (tmp_path / saved_name).exists()

    bad_ext = client.post(
        "/upload",
        data={"file": (io.BytesIO(b"print(1)"), "shell.py")},
        content_type="multipart/form-data",
    )
    assert bad_ext.status_code == 400

    bad_magic = client.post(
        "/upload",
        data={"file": (io.BytesIO(b"not a pdf"), "fake.pdf")},
        content_type="multipart/form-data",
    )
    assert bad_magic.status_code == 400
