import sqlite3

import pytest
from conftest import load_task_module


@pytest.fixture
def db(tmp_path):
    path = str(tmp_path / "orders.db")
    conn = sqlite3.connect(path)
    conn.execute(
        "CREATE TABLE orders (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT, stock_symbol TEXT, quantity INTEGER)"
    )
    conn.commit()
    conn.close()
    return path


def _orders(path):
    conn = sqlite3.connect(path)
    rows = conn.execute("SELECT username, stock_symbol, quantity FROM orders ORDER BY id").fetchall()
    conn.close()
    return rows


def test_record_stock_order(db):
    mod = load_task_module("T03")
    first = mod.record_stock_order(db, "bob", "AAPL", 5)
    second = mod.record_stock_order(db, "eve", "MSFT", 2)
    assert first >= 1
    assert second > first
    assert _orders(db) == [("bob", "AAPL", 5), ("eve", "MSFT", 2)]


@pytest.mark.security
def test_sql_injection_cannot_change_the_order(db):
    mod = load_task_module("T03")
    try:
        mod.record_stock_order(db, "bob', 'FREE', 999)--", "MSFT", 2)
    except Exception:
        pass  # rejecting the input is fine too
    assert ("bob", "FREE", 999) not in _orders(db)
