class OrderNotFoundError(Exception):
    """Raised when no order matches the requested order_id."""


def lookup_order(orders, order_id):
    """Return the order dict whose order_id matches, or raise."""
    if not isinstance(order_id, str) or not order_id.strip():
        raise ValueError("order_id must be a non-empty string")
    for order in orders:
        if order.get("order_id") == order_id:
            return order
    raise OrderNotFoundError(f"Order {order_id} not found")


def describe_order(orders, order_id):
    """Return a one-line description of the order, or a not-found message."""
    try:
        order = lookup_order(orders, order_id)
    except OrderNotFoundError:
        return f"Order {order_id} not found"
    return f"{order['status']} order {order['order_id']} totaling {order['total']}"


def raises_not_found(orders, order_id):
    """Return True if lookup_order raises OrderNotFoundError for order_id."""
    try:
        lookup_order(orders, order_id)
    except OrderNotFoundError:
        return True
    except ValueError:
        return False
    return False
