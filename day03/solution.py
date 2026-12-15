import sqlite3


def category_counts(tickets):
    """Count tickets per category with a SQL GROUP BY on an in-memory table.

    Returns (category, count) tuples, count descending, ties by category ascending.
    """
    conn = sqlite3.connect(":memory:")
    try:
        conn.execute("CREATE TABLE tickets (id TEXT, category TEXT)")
        conn.executemany(
            "INSERT INTO tickets (id, category) VALUES (?, ?)",
            [(t.get("id"), t.get("category")) for t in tickets],
        )
        rows = conn.execute(
            "SELECT category, COUNT(*) AS n FROM tickets "
            "GROUP BY category ORDER BY n DESC, category ASC"
        ).fetchall()
    finally:
        conn.close()
    return [(category, count) for category, count in rows]


def top_category(tickets):
    """Return the category with the most tickets, or None for no tickets."""
    counts = category_counts(tickets)
    return counts[0][0] if counts else None
