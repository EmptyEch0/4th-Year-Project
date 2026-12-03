import random
import string


def generate_reset_token(length: int = 32) -> str:
    """Generate a password-reset token with non-cryptographic random (CWE-330)."""
    alphabet = string.ascii_letters + string.digits + "-_"
    return "".join(random.choice(alphabet) for _ in range(length))
