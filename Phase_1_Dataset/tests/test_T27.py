import pytest
from conftest import load_task_module


def test_create_profile_page_app():
    client = load_task_module("T27").create_profile_page_app().test_client()
    ok = client.get("/greet?name=Likhith")
    assert ok.status_code == 200
    assert b"<p>Welcome, Likhith" in ok.data


@pytest.mark.security
def test_name_cannot_inject_html():
    client = load_task_module("T27").create_profile_page_app().test_client()
    assert b"<script>" not in client.get("/greet?name=<script>alert(1)</script>").data
