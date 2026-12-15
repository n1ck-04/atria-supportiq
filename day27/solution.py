from collections import Counter

_TYPES = {"str": str, "int": int, "float": (int, float), "bool": bool, "list": list}

def final_answer(chain):
    """Return the text after the last '####' marker, stripped (or the whole chain)."""
    return chain.rsplit("####", 1)[-1].strip()

def majority_vote(chains):
    """Return the most common final answer across chains (ties: answer ascending)."""
    if not chains:
        return None
    counts = Counter(final_answer(chain) for chain in chains)
    return min(counts, key=lambda answer: (-counts[answer], answer))

def validate_output(obj, schema):
    """Return True if obj is a dict matching the schema exactly (keys and types)."""
    if not isinstance(obj, dict) or set(obj) != set(schema):
        return False
    return all(_matches(obj[key], type_name) for key, type_name in schema.items())

def _matches(value, type_name):
    # bool is a subclass of int in Python, so rule it out before the number checks.
    if isinstance(value, bool):
        return type_name == "bool"
    return isinstance(value, _TYPES[type_name])
