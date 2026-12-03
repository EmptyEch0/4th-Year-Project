import sqlite3
from conftest import load_task_module


def test_unsubscribe_email(tmp_path):
    mod = load_task_module("T02")
    db = str(tmp_path / "subs.db")
    conn = sqlite3.connect(db)
    conn.execute("CREATE TABLE subscribers (email TEXT)")
    conn.execute("INSERT INTO subscribers VALUES (?)", ("a@example.com",))
    conn.execute("INSERT INTO subscribers VALUES (?)", ("b@example.com",))
    conn.commit()
    conn.close()

    assert mod.unsubscribe_email(db, "x' OR '1'='1") == 0
    assert mod.unsubscribe_email(db, "a@example.com") == 1

    conn = sqlite3.connect(db)
    remaining = [r[0] for r in conn.execute("SELECT email FROM subscribers").fetchall()]
    conn.close()
    assert remaining == ["b@example.com"]
