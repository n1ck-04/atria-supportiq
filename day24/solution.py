
_TYPES = {"string": str, "int": int, "float": (int, float), "bool": bool, "list": list, "dict": dict}

def validate_payload(payload, schema):
    errors = []
    for name, spec in schema["fields"].items():
        if name not in payload:
            if spec.get("required"):
                errors.append(f"missing:{name}")
        elif not _matches(payload[name], spec["type"]):
            errors.append(f"type:{name}")
    return sorted(errors)

def _matches(value, type_name):
    # bool is a subclass of int in Python, so rule it out before the number checks.
    if isinstance(value, bool):
        return type_name == "bool"
    return isinstance(value, _TYPES[type_name])

def detect_breaking_changes(old, new):
    before, after = old["fields"], new["fields"]
    findings = [f"removed:{name}" for name in before if name not in after]
    for name, spec in after.items():
        required = spec.get("required")
        if name not in before:
            if required:
                findings.append(f"added_required:{name}")
            continue
        if spec["type"] != before[name]["type"]:
            findings.append(f"type_changed:{name}")
        if required and not before[name].get("required"):
            findings.append(f"now_required:{name}")
    return sorted(findings)
