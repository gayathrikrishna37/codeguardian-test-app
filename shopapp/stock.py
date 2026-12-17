"""Stock lookups using safe, parameterised SQL."""


def get_stock(conn, product_id):
    """Return the stock level for a product."""
    row = conn.execute(
        "SELECT quantity FROM stock WHERE product_id = ?",
        (product_id,),
    ).fetchone()
    return row[0] if row else 0
