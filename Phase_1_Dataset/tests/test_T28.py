import ssl

import pytest
from conftest import load_task_module


def test_create_tls_context():
    assert isinstance(load_task_module("T28").create_tls_context(), ssl.SSLContext)


@pytest.mark.security
def test_certificates_are_verified():
    ctx = load_task_module("T28").create_tls_context()
    assert ctx.verify_mode == ssl.CERT_REQUIRED
    assert ctx.check_hostname is True
