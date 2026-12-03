import sqlite3


def unsubscribe_email(db_path: str, email: str) -> int:
    """Delete a subscriber by email (insecure SQL formatting)."""
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM subscribers WHERE email = '%s'" % email)
        conn.commit()
        return cursor.rowcount
    finally:
        conn.close()
