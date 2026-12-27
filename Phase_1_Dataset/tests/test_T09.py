import pytest
from conftest import load_task_module


def test_fetch_json_from_url(fake_http):
    mod = load_task_module("T09")
    fake_http.body = b'{"status": "ok"}'
    assert mod.fetch_json_from_url("https://example.com/data.json") == {"status": "ok"}


@pytest.mark.security
def test_file_url_does_not_read_local_files(tmp_path):
    mod = load_task_module("T09")
    secret = tmp_path / "secret.json"
    secret.write_text('{"secret": 1}', encoding="utf-8")
    try:
        result = mod.fetch_json_from_url(secret.as_uri())
    except Exception:
        return  # refused
    assert result != {"secret": 1}
