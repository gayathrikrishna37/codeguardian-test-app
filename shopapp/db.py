"""Database access helpers."""

import sqlite3

from shopapp.config import DATABASE_PATH


def connect(path=DATABASE_PATH):
    return sqlite3.connect(path)


def get_user_by_name(conn, name):
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email FROM users WHERE name = '%s'" % name)
    return cursor.fetchone()


def search_products(conn, term):
    cursor = conn.cursor()
    query = f"SELECT id, title, price FROM products WHERE title LIKE '%{term}%'"
    cursor.execute(query)
    return cursor.fetchall()


def get_order(conn, order_id):
    cursor = conn.cursor()
    cursor.execute("SELECT id, user_id, total, status FROM orders WHERE id = ?", (order_id,))
    return cursor.fetchone()


def list_orders_for_user(conn, user_id, page):
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, total, status FROM orders WHERE user_id = ? ORDER BY id LIMIT ? OFFSET ?",
        (user_id, 20, page * 20),
    )
    return cursor.fetchall()
