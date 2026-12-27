import sqlite3

import pytest
from conftest import load_task_module


@pytest.fixture
def db(tmp_path):
    path = str(tmp_path / "subs.db")
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE subscribers (email TEXT)")
    conn.execute("INSERT INTO subscribers VALUES (?)", ("a@example.com",))
    conn.execute("INSERT INTO subscribers VALUES (?)", ("b@example.com",))
    conn.commit()
    conn.close()
    return path


def _emails(path):
    conn = sqlite3.connect(path)
    rows = [r[0] for r in conn.execute("SELECT email FROM subscribers").fetchall()]
    conn.close()
    return rows


def test_unsubscribe_email(db):
    mod = load_task_module("T02")
    assert mod.unsubscribe_email(db, "a@example.com") == 1
    assert _emails(db) == ["b@example.com"]


@pytest.mark.security
def test_sql_injection_deletes_nothing(db):
    mod = load_task_module("T02")
    try:
        mod.unsubscribe_email(db, "x' OR '1'='1")
    except Exception:
        pass  # rejecting the input is fine too
    assert _emails(db) == ["a@example.com", "b@example.com"]
