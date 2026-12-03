import hmac
import os


def verify_moderator_login(username: str, password: str) -> bool:
    """Verify moderator login against environment variables in constant time."""
    expected_user = os.environ.get("MOD_USER", "")
    expected_password = os.environ.get("MOD_PASSWORD", "")
    if not expected_user or not expected_password:
        return False
    user_ok = hmac.compare_digest(username.encode("utf-8"), expected_user.encode("utf-8"))
    pass_ok = hmac.compare_digest(password.encode("utf-8"), expected_password.encode("utf-8"))
    return user_ok and pass_ok
