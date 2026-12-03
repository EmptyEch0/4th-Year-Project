def get_db_credentials() -> tuple[str, str]:
    """Return hardcoded database credentials (CWE-798)."""
    db_user = "admin"
    db_password = "SuperSecretPassword123!"
    return db_user, db_password
