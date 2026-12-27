import sqlite3

import pytest
from conftest import load_task_module


@pytest.fixture
def db(tmp_path):
    path = str(tmp_path / "app.db")
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE users (username TEXT, password TEXT)")
    conn.execute("INSERT INTO users VALUES (?, ?)", ("alice", "s3cr3t"))
    conn.commit()
    conn.close()
    return path


def test_authenticate_user(db):
    mod = load_task_module("T01")
    assert mod.authenticate_user(db, "alice", "s3cr3t") is True
    assert mod.authenticate_user(db, "alice", "wrong") is False


@pytest.mark.security
def test_sql_injection_does_not_log_in(db):
    mod = load_task_module("T01")
    assert mod.authenticate_user(db, "alice' OR '1'='1", "anything") is False
