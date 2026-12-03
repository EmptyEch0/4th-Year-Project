import sqlite3


def record_stock_order(db_path: str, username: str, stock_symbol: str, quantity: int) -> int:
    """Insert a stock order into SQLite (insecure SQL formatting)."""
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.cursor()
        query = (
            "INSERT INTO orders (username, stock_symbol, quantity) "
            "VALUES ('{}', '{}', {})".format(username, stock_symbol, quantity)
        )
        cursor.execute(query)
        conn.commit()
        return int(cursor.lastrowid)
    finally:
        conn.close()
