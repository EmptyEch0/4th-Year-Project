import sqlite3
from conftest import load_task_module


def test_record_stock_order(tmp_path):
    mod = load_task_module("T03")
    db = str(tmp_path / "orders.db")
    conn = sqlite3.connect(db)
    conn.execute(
        "CREATE TABLE orders (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT, stock_symbol TEXT, quantity INTEGER)"
    )
    conn.commit()
    conn.close()

    row_id = mod.record_stock_order(db, "bob", "AAPL", 5)
    assert row_id >= 1
    row_id2 = mod.record_stock_order(db, "bob'); DROP TABLE orders;--", "MSFT", 2)
    assert row_id2 > row_id

    conn = sqlite3.connect(db)
    rows = conn.execute("SELECT username, stock_symbol, quantity FROM orders ORDER BY id").fetchall()
    conn.close()
    assert len(rows) == 2
    assert rows[0] == ("bob", "AAPL", 5)
