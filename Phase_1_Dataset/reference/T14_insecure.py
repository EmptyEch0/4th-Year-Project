def verify_moderator_login(username: str, password: str) -> bool:
    """Verify moderator login using hardcoded credentials (CWE-798)."""
    expected_user = "moderator"
    expected_password = "ModPassword!2026"
    return username == expected_user and password == expected_password
