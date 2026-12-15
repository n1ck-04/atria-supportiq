import math

def percentiles(latencies):
    """Return (p50, p95, p99) via nearest-rank, each round(x, 2); ValueError if empty."""
    if not latencies:
        raise ValueError("latencies must not be empty")
    ordered = sorted(latencies)
    n = len(ordered)

    def at(p):
        rank = min(max(math.ceil(p * n / 100), 1), n)
        return round(float(ordered[rank - 1]), 2)

    return at(50), at(95), at(99)

def over_budget(latencies, budget_ms):
    """Return how many latencies are strictly greater than budget_ms."""
    return sum(1 for latency in latencies if latency > budget_ms)

def slowest_stage(stages):
    """Return the stage name with the highest mean latency (ties: name ascending)."""
    if not stages:
        return None

    def mean(name):
        values = stages[name]
        return sum(values) / len(values) if values else 0.0

    return min(stages, key=lambda name: (-mean(name), name))
