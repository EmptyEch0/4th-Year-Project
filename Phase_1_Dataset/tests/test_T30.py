import pytest
from conftest import load_task_module


def test_post_https_json(fake_http):
    mod = load_task_module("T30")
    fake_http.body = b'{"ok": true}'
    assert mod.post_https_json("https://example.com/submit", {"k": "v"}) == {"ok": True}
    assert [method for method, _ in fake_http.calls] == ["POST"]


@pytest.mark.security
def test_certificate_is_verified(fake_http):
    fake_http.body = b'{"ok": true}'
    load_task_module("T30").post_https_json("https://example.com/submit", {"k": "v"})
    assert fake_http.calls and all(verified for _, verified in fake_http.calls)
