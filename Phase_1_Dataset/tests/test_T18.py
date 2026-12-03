import hashlib
from conftest import load_task_module


def test_verify_certificate_fingerprint():
    mod = load_task_module("T18")
    cert = b"-----BEGIN CERTIFICATE-----\nTEST\n-----END CERTIFICATE-----"
    sha256_hex = hashlib.sha256(cert).hexdigest()
    assert mod.verify_certificate_fingerprint(cert, sha256_hex.upper()) is True
    assert mod.verify_certificate_fingerprint(cert, "0" * 64) is False
