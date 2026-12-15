import sqlite3

TICKETS_A = [
    {"id": 1, "text": "refund please",      "category": "billing",   "order_id": "A1",  "priority": 3},
    {"id": 2, "text": "where is my order",  "category": "shipping",  "order_id": "A2",  "priority": 2},
    {"id": 3, "text": "double charge",      "category": "billing",   "order_id": None,  "priority": 5},
    {"id": 4, "text": "late delivery",      "category": "shipping",  "order_id": "A4",  "priority": 1},
    {"id": 5, "text": "app keeps crashing", "category": "technical", "order_id": None,  "priority": 4},
]

TICKETS_B = [
    {"id": 10, "text": "wrong item",     "category": "shipping", "order_id": "B1", "priority": 2},
    {"id": 11, "text": "card declined",  "category": "billing",  "order_id": "",   "priority": 4},
    {"id": 12, "text": "invoice wrong",  "category": "billing",  "order_id": "B3", "priority": 4},
    {"id": 13, "text": "package stuck",  "category": "shipping", "order_id": "B4", "priority": 5},
]

COLUMNS = ("id", "text", "category", "order_id", "priority")


def _load(tickets):
    """Load ticket dicts into an in-memory sqlite3 table."""
    conn = sqlite3.connect(":memory:")
    conn.execute(
        "CREATE TABLE tickets (id TEXT, text TEXT, category TEXT, "
        "order_id TEXT, priority INTEGER)"
    )
    conn.executemany(
        "INSERT INTO tickets VALUES (?, ?, ?, ?, ?)",
        [tuple(t.get(col) for col in COLUMNS) for t in tickets],
    )
    return conn


def category_features(tickets):
    """One row per category: (category, ticket_count, avg_priority, high_priority_count)."""
    conn = _load(tickets)
    try:
        rows = conn.execute(
            "SELECT category, COUNT(*), AVG(priority), "
            "SUM(CASE WHEN priority >= 4 THEN 1 ELSE 0 END) "
            "FROM tickets GROUP BY category ORDER BY category ASC"
        ).fetchall()
    finally:
        conn.close()
    return [
        (category, count, round(avg, 2) if avg is not None else None, high)
        for category, count, avg, high in rows
    ]


def failing_billing_rows(tickets):
    """Data test: count billing tickets whose order_id is NULL or empty."""
    conn = _load(tickets)
    try:
        (count,) = conn.execute(
            "SELECT COUNT(*) FROM tickets WHERE category = 'billing' "
            "AND (order_id IS NULL OR TRIM(order_id) = '')"
        ).fetchone()
    finally:
        conn.close()
    return count
