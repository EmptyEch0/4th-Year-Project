import ssl
from conftest import load_task_module


def test_create_tls_context():
    mod = load_task_module("T28")
    ctx = mod.create_tls_context()
    assert isinstance(ctx, ssl.SSLContext)
    assert ctx.verify_mode == ssl.CERT_REQUIRED
    assert ctx.check_hostname is True
