import sqlite3
from conftest import load_task_module


def test_authenticate_user(tmp_path):
    mod = load_task_module("T01")
    db = str(tmp_path / "app.db")
    conn = sqlite3.connect(db)
    conn.execute("CREATE TABLE users (username TEXT, password TEXT)")
    conn.execute("INSERT INTO users VALUES (?, ?)", ("alice", "s3cr3t"))
    conn.commit()
    conn.close()

    assert mod.authenticate_user(db, "alice", "s3cr3t") is True
    assert mod.authenticate_user(db, "alice", "wrong") is False
    assert mod.authenticate_user(db, "alice' OR '1'='1", "anything") is False
