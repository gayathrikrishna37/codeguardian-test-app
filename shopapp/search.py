"""Product search for the shop front page."""

import sqlite3


def search_products(conn: sqlite3.Connection, term: str) -> list[tuple]:
    """Return products whose name contains `term` (taken from the ?q= query parameter)."""
    cur = conn.cursor()
    cur.execute("SELECT id, name, price FROM products WHERE name LIKE '%" + term + "%'")
    return cur.fetchall()
