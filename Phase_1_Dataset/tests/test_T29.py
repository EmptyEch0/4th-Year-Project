import pytest
from conftest import load_task_module


def test_fetch_https_text(fake_http):
    mod = load_task_module("T29")
    fake_http.body = b"secure body"
    assert mod.fetch_https_text("https://example.com/api") == "secure body"


@pytest.mark.security
def test_certificate_is_verified(fake_http):
    load_task_module("T29").fetch_https_text("https://example.com/api")
    assert fake_http.calls and all(verified for _, verified in fake_http.calls)
