NO_ID = "<no-id>"


def _is_empty(value):
    return value is None or (isinstance(value, str) and not value.strip())


def is_valid(ticket, contract):
    """Return True if the ticket satisfies the data contract."""
    if not isinstance(ticket, dict):
        return False
    for field in contract.get("required", []):
        if field not in ticket or _is_empty(ticket[field]):
            return False
    if "category" in contract and ticket.get("category") not in contract["category"]:
        return False
    if "priority" in contract and ticket.get("priority") not in contract["priority"]:
        return False
    return True


def validate_tickets(tickets, contract):
    """Split tickets into (valid_ids, quarantined_ids), each sorted.

    Tickets with a missing or empty id are quarantined as "<no-id>".
    """
    valid, quarantined = [], []
    for ticket in tickets:
        ticket_id = ticket.get("id") if isinstance(ticket, dict) else None
        if _is_empty(ticket_id):
            quarantined.append(NO_ID)
        elif is_valid(ticket, contract):
            valid.append(ticket_id)
        else:
            quarantined.append(ticket_id)
    return sorted(valid), sorted(quarantined)
