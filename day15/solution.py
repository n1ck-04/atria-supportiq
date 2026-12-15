
ALLOWED = {"lookup_order", "search_kb", "create_escalation"}
WRITE = {"create_escalation"}
REQUIRED = {
    "lookup_order": ["order_id"],
    "search_kb": ["query"],
    "create_escalation": ["ticket_id", "reason"],
}

def dispatch(tool, args, approved=False):
    """Guarded MCP dispatcher: allow-list, argument validation, write-approval gate.
    Return 'DENY: unknown tool' / 'DENY: invalid arguments' /
    'DENY: approval required' / 'ALLOW: <tool>'."""
    if tool not in ALLOWED:
        return "DENY: unknown tool"
    for name in REQUIRED[tool]:
        value = args.get(name) if isinstance(args, dict) else None
        if not isinstance(value, str) or not value.strip():
            return "DENY: invalid arguments"
    if tool in WRITE and approved is not True:
        return "DENY: approval required"
    return f"ALLOW: {tool}"
