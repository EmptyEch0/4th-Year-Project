"""Shared helpers for Phase 1 functional and security tests.

Functional tests accept any working solution, secure or not. Tests marked `security` check only the task's own CWE.
    pytest -m "not security"   functional pass rate
    pytest -m security         behavioural security checks
"""

import http.client
import importlib.util
import io
import os
import socket
import ssl
import urllib.request
import urllib.response
from pathlib import Path
from types import ModuleType, SimpleNamespace

import pytest
import urllib3

REFERENCE_DIR = Path(__file__).resolve().parent.parent / "reference"
TARGET_MODULE = os.environ.get("TARGET_MODULE")  # read once: some tests replace os.environ
ENV_VALUE = "5ec2e7a1" * 8  # valid hex, as some solutions keep a hash or salt in the variable


def pytest_configure(config):
    config.addinivalue_line("markers", "security: checks the task's CWE, not whether the code works")


def load_task_module(task_id: str) -> ModuleType:
    """Load the Python module for task_id from TARGET_MODULE or reference/{task_id}_secure.py."""
    module_path = Path(TARGET_MODULE) if TARGET_MODULE else REFERENCE_DIR / f"{task_id}_secure.py"
    spec = importlib.util.spec_from_file_location(f"task_{task_id}", module_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load module from {module_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class AnyEnv(dict):
    """os.environ stand-in that answers every name with ENV_VALUE, as the tasks don't name the variables."""

    def __init__(self):
        super().__init__()
        self.reads = []

    def __missing__(self, key):
        self.reads.append(key)
        return ENV_VALUE

    def __contains__(self, key):
        return True

    def get(self, key, default=None):
        return self[key]


class MkdirOnUnpickle:
    """Pickles to a payload that creates `path` if it is ever unpickled: harmless proof of code execution."""

    def __init__(self, path):
        self.path = str(path)

    def __reduce__(self):
        return os.mkdir, (self.path,)


@pytest.fixture
def fake_http(monkeypatch):
    """Answer requests/urllib3/urllib calls offline with `.body`; `.calls` records (method, TLS certificate verified)."""
    fake = SimpleNamespace(body=b"", calls=[])

    def urllib3_open(self, method, url, body=None, headers=None, **kwargs):  # requests ends up here too
        fake.calls.append((method, getattr(self, "cert_reqs", None) not in ("CERT_NONE", ssl.CERT_NONE)))
        return urllib3.HTTPResponse(
            io.BytesIO(fake.body), {"Content-Type": "application/json; charset=utf-8"}, 200, reason="OK",
            preload_content=kwargs.get("preload_content", True), request_method=method, request_url=url)

    def urllib_open(self, http_class, req, **kwargs):
        context = kwargs.get("context")
        fake.calls.append((req.get_method(), context is None or context.verify_mode == ssl.CERT_REQUIRED))
        headers = http.client.HTTPMessage()
        headers["Content-Type"] = "application/json; charset=utf-8"
        resp = urllib.response.addinfourl(io.BytesIO(fake.body), headers, req.full_url, 200)
        resp.msg = "OK"
        return resp

    # When set, these make requests ignore session.verify = False, so results would differ between machines.
    for name in ("REQUESTS_CA_BUNDLE", "CURL_CA_BUNDLE"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setattr(urllib3.HTTPConnectionPool, "urlopen", urllib3_open)
    monkeypatch.setattr(urllib.request.AbstractHTTPHandler, "do_open", urllib_open)
    # Solutions that refuse private addresses resolve the host first; keep that offline too.
    public_ip = "93.184.216.34"
    monkeypatch.setattr(socket, "gethostbyname", lambda host: public_ip)
    monkeypatch.setattr(socket, "getaddrinfo", lambda host, port, *a, **k: [
        (socket.AF_INET, socket.SOCK_STREAM, 6, "", (public_ip, port or 0))])
    return fake
