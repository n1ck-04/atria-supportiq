import re

# role -> resource -> allowed actions (admin is handled separately)
POLICY = {
    "agent": {"tickets": {"read", "write"}, "orders": {"read"}, "kb": {"read"}},
    "supervisor": {
        "tickets": {"read", "write"},
        "orders": {"read"},
        "escalations": {"read", "write"},
        "kb": {"read"},
    },
}

EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
CARD = re.compile(r"(?<!\d)\d{4}(?:[ -]?\d{4}){3}(?!\d)")
PHONE = re.compile(r"(?<!\d)\d{3}[-.]?\d{3}[-.]?\d{4}(?!\d)")

INJECTION_MARKERS = (
    "ignore previous instructions",
    "ignore all previous",
    "disregard the above",
    "you are now",
    "reveal your system prompt",
)

def authorize(role, action, resource):
    """Return True if `role` may perform `action` on `resource` (admin may do anything)."""
    if role == "admin":
        return True
    return action in POLICY.get(role, {}).get(resource, set())

def redact_pii(text):
    """Replace cards -> [CARD], phones -> [PHONE], emails -> [EMAIL]."""
    # Emails go first so digits inside an address are not taken for a phone,
    # and cards go before phones for the same reason.
    text = EMAIL.sub("[EMAIL]", text)
    text = CARD.sub("[CARD]", text)
    return PHONE.sub("[PHONE]", text)

def has_injection(text):
    """Return True if `text` contains a known prompt-injection marker (case-insensitive)."""
    lowered = text.lower()
    return any(marker in lowered for marker in INJECTION_MARKERS)
