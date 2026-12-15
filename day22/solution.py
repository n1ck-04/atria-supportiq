
import math

def psi(baseline, current, eps=0.0001):
    total = 0.0
    for b, c in zip(_proportions(baseline, eps), _proportions(current, eps)):
        total += (c - b) * math.log(c / b)
    return round(total, 2)

def _proportions(counts, eps):
    total = sum(counts)
    return [max(count / total if total else 0.0, eps) for count in counts]

def drift_alert(baseline, current, threshold):
    return psi(baseline, current) >= threshold

def most_shifted_bin(baseline, current):
    base_total = sum(baseline) or 1
    cur_total = sum(current) or 1
    # Compare c/cur_total with b/base_total by cross-multiplying, so float
    # rounding cannot break a tie. max() keeps the first (lowest) index.
    shifts = [abs(c * base_total - b * cur_total) for b, c in zip(baseline, current)]
    return max(range(len(shifts)), key=shifts.__getitem__)
