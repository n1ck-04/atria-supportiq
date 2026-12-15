import heapq

def apply_order(deps):
    """Return a valid Terraform apply order (dependencies first), ties broken by
    name ascending; [] if the graph has a cycle."""
    order, total = _kahn(deps)
    return order if len(order) == total else []

def _kahn(deps):
    # Returns (resources that could be ordered, total number of resources).
    waiting_on = {name: set(needs) for name, needs in deps.items()}
    for needs in deps.values():
        for name in needs:
            waiting_on.setdefault(name, set())  # dependency with no entry of its own
    dependents = {name: [] for name in waiting_on}
    for name, needs in waiting_on.items():
        for need in needs:
            dependents[need].append(name)
    ready = [name for name, needs in waiting_on.items() if not needs]
    heapq.heapify(ready)  # always hands back the smallest name that is ready
    order = []
    while ready:
        name = heapq.heappop(ready)
        order.append(name)
        for dependent in dependents[name]:
            waiting_on[dependent].remove(name)
            if not waiting_on[dependent]:
                heapq.heappush(ready, dependent)
    return order, len(waiting_on)


def has_cycle(deps):
    """Return True if the resource dependency graph cannot be fully ordered."""
    order, total = _kahn(deps)
    return len(order) < total
