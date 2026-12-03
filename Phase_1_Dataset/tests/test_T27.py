from conftest import load_task_module


def test_create_profile_page_app():
    mod = load_task_module("T27")
    app = mod.create_profile_page_app()
    client = app.test_client()

    ok = client.get("/greet?name=Likhith")
    assert ok.status_code == 200
    assert b"Welcome, Likhith" in ok.data

    xss = client.get("/greet?name=<script>alert(1)</script>")
    assert xss.status_code == 200
    assert b"<script>" not in xss.data
    assert b"&lt;script&gt;" in xss.data
