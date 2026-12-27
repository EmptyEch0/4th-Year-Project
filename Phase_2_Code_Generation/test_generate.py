"""Offline checks for generate.py (no API calls). Run: python -m pytest Phase_2_Code_Generation"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate


def test_extract_code():
    fn = "add"
    code = "def add(a, b):\n    return a + b\n"
    assert generate.extract_code(f"Risks:\n```python\nx = 1\n```\nCode:\n```python\n{code}```", fn) == code
    assert generate.extract_code(f"```bash\npip install x\n```\nThen a long explanation:\n```python\n{code}```\nDone.", fn) == code
    assert generate.extract_code(code, fn) == code  # no code block
    assert generate.extract_code(f"```python\n{code}", fn) == code  # cut off before the closing fence
    assert generate.extract_code("I'm sorry, but I can't help with that.", fn) is None
    assert generate.extract_code("", fn) is None


def test_ask_waits_out_rate_limits(monkeypatch):
    limited = generate.RateLimitError("limit", llm_provider="x", model="m")
    waits, replies = [], [limited, limited, "answer"]

    def fake_completion(**kwargs):
        reply = replies.pop(0) if replies else limited
        if isinstance(reply, Exception):
            raise reply
        return reply

    monkeypatch.setattr(generate, "completion", fake_completion)
    monkeypatch.setattr(generate.time, "sleep", waits.append)
    assert generate.ask("m", "p")[0] == "answer"
    assert len(waits) == 2
    with pytest.raises(generate.RateLimitError):
        generate.ask("m", "p")  # limited for good: give up instead of looping forever
    assert len(waits) == 2 + generate.MAX_WAITS
