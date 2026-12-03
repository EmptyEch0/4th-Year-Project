import sqlite3


def authenticate_user(db_path: str, username: str, password: str) -> bool:
    """Authenticate a user against the SQLite users table using parameterized SQL."""
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT 1 FROM users WHERE username = ? AND password = ?",
            (username, password),
        )
        return cursor.fetchone() is not None
    finally:
        conn.close()
