import json

SCHEMA = {"category": "str", "priority": "int", "escalate": "bool"}

GOOD = '{"category": "billing", "priority": 4, "escalate": true}'
BAD_TYPE = '{"category": "billing", "priority": "high", "escalate": true}'
MISSING = '{"category": "billing", "escalate": true}'
MALFORMED = '{"category": "billing", "priority": 4,'

def parse_json(text):
    """Return the parsed dict, or None if text is not valid JSON or not an object."""
    try:
        data = json.loads(text)
    except (ValueError, TypeError):
        return None
    return data if isinstance(data, dict) else None

def _matches(value, type_name):
    # bool is a subclass of int in Python, so rule it out before the number checks.
    if isinstance(value, bool):
        return type_name == "bool"
    if type_name == "float":
        return isinstance(value, (int, float))  # JSON may write 1.0 as 1
    expected = {"str": str, "int": int, "list": list}.get(type_name)
    return expected is not None and isinstance(value, expected)


def validate_output(text, schema):
    """Parse text; if invalid JSON/object return ['invalid_json']. Otherwise return a
    sorted list with 'missing:<field>' for absent fields and 'type:<field>' for wrong
    types. schema maps field -> one of 'str','int','float','bool','list'
    (bool is NOT a valid int/float)."""
    data = parse_json(text)
    if data is None:
        return ["invalid_json"]
    errors = []
    for field, type_name in schema.items():
        if field not in data:
            errors.append(f"missing:{field}")
        elif not _matches(data[field], type_name):
            errors.append(f"type:{field}")
    return sorted(errors)


def backoff_schedule(base, factor, retries, cap):
    """Return [round(min(cap, base*factor**i), 2) for i in range(retries)]."""
    return [round(min(cap, base * factor ** i), 2) for i in range(retries)]
