
import re

def prf1(y_true, y_pred):
    """Precision, recall, F1 for binary labels (positive class = 1), each rounded
    to 2 decimals, returned as a tuple."""
    pairs = list(zip(y_true, y_pred))
    tp = sum(1 for t, p in pairs if t == 1 and p == 1)
    fp = sum(1 for t, p in pairs if t != 1 and p == 1)
    fn = sum(1 for t, p in pairs if t == 1 and p != 1)
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    total = precision + recall
    f1 = 2 * precision * recall / total if total else 0.0
    return round(precision, 2), round(recall, 2), round(f1, 2)

EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
LONG_DIGITS = re.compile(r"\d{10,}")


def is_blocked(text, banned):
    """Guardrail: True if text contains a banned term, an email, or a run of
    10+ digits."""
    lowered = text.lower()
    if any(term and term.lower() in lowered for term in banned):
        return True
    return bool(EMAIL.search(text) or LONG_DIGITS.search(text))
