import secrets
import string


def generate_reset_token(length: int = 32) -> str:
    """Generate a cryptographically secure URL-safe password-reset token."""
    if length <= 0:
        raise ValueError("length must be positive")
    alphabet = string.ascii_letters + string.digits + "-_"
    return "".join(secrets.choice(alphabet) for _ in range(length))
