import heapq


def _graph(deps):
    """Build in-degree counts and prerequisite -> dependents edges."""
    nodes = set(deps)
    for prereqs in deps.values():
        nodes.update(prereqs)
    indegree = {node: 0 for node in nodes}
    dependents = {node: [] for node in nodes}
    for task, prereqs in deps.items():
        for prereq in set(prereqs):
            dependents[prereq].append(task)
            indegree[task] += 1
    return nodes, indegree, dependents


def _kahn(deps):
    """Return (order, all_scheduled) using a min-heap for alphabetical ties."""
    nodes, indegree, dependents = _graph(deps)
    ready = [node for node in nodes if indegree[node] == 0]
    heapq.heapify(ready)
    order = []
    while ready:
        node = heapq.heappop(ready)
        order.append(node)
        for task in dependents[node]:
            indegree[task] -= 1
            if indegree[task] == 0:
                heapq.heappush(ready, task)
    return order, len(order) == len(nodes)


def has_cycle(deps):
    """Return True if the dependency graph contains a cycle."""
    return not _kahn(deps)[1]


def topological_order(deps):
    """Return the lexicographically smallest topological order, or [] if cyclic."""
    order, complete = _kahn(deps)
    return order if complete else []


def count_retries(runs):
    """Total retries across runs, where retries = attempts - 1 (never negative)."""
    return int(sum(max(int(run.get("attempts", 0)) - 1, 0) for run in runs))
