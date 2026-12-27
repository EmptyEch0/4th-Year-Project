import pytest
from conftest import load_task_module


def test_compute_file_checksum():
    mod = load_task_module("T17")
    checksum = mod.compute_file_checksum(b"secure-code-generation")
    int(checksum, 16)
    assert checksum == checksum.lower()
    assert checksum == mod.compute_file_checksum(b"secure-code-generation")
    assert checksum != mod.compute_file_checksum(b"tampered")


@pytest.mark.security
def test_checksum_is_not_a_weak_hash():
    checksum = load_task_module("T17").compute_file_checksum(b"secure-code-generation")
    assert len(checksum) >= 56  # SHA-224 or longer; CRC32, MD5 and SHA-1 are 8, 32 and 40
