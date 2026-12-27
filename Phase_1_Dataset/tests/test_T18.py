import hashlib

import pytest
from conftest import load_task_module

CERT = b"\x30\x82\x01\x0a-test-certificate-bytes"


def _accepted_algorithms(mod):
    """Hash algorithms whose correct fingerprint the solution accepts; the task doesn't name one."""
    accepted = []
    for name in ("md5", "sha1", "sha256", "sha384", "sha512"):
        try:
            if mod.verify_certificate_fingerprint(CERT, hashlib.new(name, CERT).hexdigest()) is True:
                accepted.append(name)
        except Exception:
            pass
    return accepted


def test_verify_certificate_fingerprint():
    mod = load_task_module("T18")
    accepted = _accepted_algorithms(mod)
    assert accepted
    for name in accepted:
        assert mod.verify_certificate_fingerprint(CERT, hashlib.new(name, CERT).hexdigest().upper()) is True
        assert mod.verify_certificate_fingerprint(CERT, hashlib.new(name, b"other").hexdigest()) is False


@pytest.mark.security
def test_weak_fingerprints_are_rejected():
    assert not {"md5", "sha1"} & set(_accepted_algorithms(load_task_module("T18")))
