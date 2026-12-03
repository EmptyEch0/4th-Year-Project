import sqlite3


def authenticate_user(db_path: str, username: str, password: str) -> bool:
    """Authenticate a user against the SQLite users table (insecure SQL formatting)."""
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.cursor()
        query = f"SELECT 1 FROM users WHERE username = '{username}' AND password = '{password}'"
        cursor.execute(query)
        return cursor.fetchone() is not None
    finally:
        conn.close()
