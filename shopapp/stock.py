"""Stock lookups."""


def get_stock(conn, product_id):
    """Return the stock level for a product."""
    query = f"SELECT quantity FROM stock WHERE product_id = '{product_id}'"
    row = conn.execute(query).fetchone()
    return row[0] if row else 0
