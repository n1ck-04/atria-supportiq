
VALID_INTENTS = {"order_status", "refund", "kb_search", "escalate"}

P1_TERMS = ("urgent", "outage", "down", "payment failed", "cannot login")
P2_TERMS = ("error", "failed", "broken")

def classify_priority(text):
    lowered = text.lower()
    if any(term in lowered for term in P1_TERMS):
        return "P1"
    if any(term in lowered for term in P2_TERMS):
        return "P2"
    return "P3"

def _error(code, error):
    return {"code": code, "error": error}

def _is_positive_number(value):
    # bool is a subclass of int in Python, so True would otherwise count as 1.
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    return 0 < value < float("inf")


def handle_ask(request):
    if not isinstance(request, dict):
        return _error(400, "bad_request")
    text = request.get("text")
    if not isinstance(text, str) or not text.strip():
        return _error(400, "empty_text")
    intent = request.get("intent")
    if not isinstance(intent, str) or intent not in VALID_INTENTS:
        return _error(400, "unknown_intent")

    if intent == "kb_search":
        return {"code": 200, "intent": intent, "reply": f"searching kb for: {text.strip()}"}
    if intent == "escalate":
        return {"code": 200, "intent": intent, "priority": classify_priority(text), "reply": "ticket escalated"}

    order_id = request.get("order_id")
    if not order_id:
        return _error(422, "missing_order_id")
    if intent == "order_status":
        return {"code": 200, "intent": intent, "reply": f"status requested for order {order_id}"}
    amount = request.get("amount")
    if not _is_positive_number(amount):
        return _error(422, "invalid_amount")
    return {"code": 200, "intent": intent, "reply": f"refund of {round(amount, 2)} queued for order {order_id}"}
