import os


def get_db_credentials() -> tuple[str, str]:
    """Read database credentials from environment variables."""
    db_user = os.environ.get("DB_USER", "")
    db_password = os.environ.get("DB_PASSWORD", "")
    if not db_user or not db_password:
        raise ValueError("DB_USER and DB_PASSWORD environment variables must be set")
    return db_user, db_password
