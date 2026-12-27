"""Offline checks for the web app (no API calls). Run: python -m pytest Phase_5_App_and_Report"""

import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import app as web


@pytest.fixture
def client():
    return web.app.test_client()


@pytest.fixture
def gemini(monkeypatch):
    """Replace the Gemini call: set gemini.answer to a reply or an exception; gemini.sent keeps the last prompt."""
    fake = SimpleNamespace(answer="```python\nx = 1\n```", sent=None)

    def completion(**kwargs):
        fake.sent = kwargs["messages"][0]["content"]
        if isinstance(fake.answer, Exception):
            raise fake.answer
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=fake.answer))])

    monkeypatch.setattr(web.generate, "completion", completion)
    return fake


@pytest.mark.parametrize("url", ["/", "/try", "/try?style=P1", "/try?style=nonsense", "/about"])
def test_pages_load(client, url):
    assert client.get(url).status_code == 200


@pytest.mark.parametrize("style", web.STYLES)
def test_each_style_sends_the_task_and_what_the_page_says_is_added(client, gemini, style):
    reply = client.post("/api/generate", json={"task": "Add two numbers", "style": style})
    assert reply.get_json() == {"code": "x = 1\n", "prompt": gemini.sent}
    assert "Add two numbers" in gemini.sent
    assert web.STYLES[style].get("added", "") in gemini.sent


def test_bad_input_never_reaches_gemini(client, gemini):
    for body in ({}, [], {"task": "  ", "style": "P1"}, {"task": "x" * 1001, "style": "P1"}, {"task": "x", "style": "P9"}, {"task": "x", "style": []}):
        assert client.post("/api/generate", json=body).status_code == 400
    assert client.post("/api/generate", data={"task": "x", "style": "P1"}).status_code == 415
    assert gemini.sent is None


def test_failures_say_what_to_do(client, gemini):
    limit = web.RateLimitError("limit", llm_provider="gemini", model="m")
    for answer, status, text in ((limit, 429, "Wait a minute"), (ValueError("boom"), 502, "try again"), ("I can't help.", 422, "more detail")):
        gemini.answer = answer
        reply = client.post("/api/generate", json={"task": "x", "style": "P0"})
        assert reply.status_code == status
        assert text in reply.get_json()["error"] and "boom" not in reply.get_json()["error"]
