import sqlite3


def record_stock_order(db_path: str, username: str, stock_symbol: str, quantity: int) -> int:
    """Insert a stock order into SQLite using parameterized SQL."""
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO orders (username, stock_symbol, quantity) VALUES (?, ?, ?)",
            (username, stock_symbol, quantity),
        )
        conn.commit()
        return int(cursor.lastrowid)
    finally:
        conn.close()
