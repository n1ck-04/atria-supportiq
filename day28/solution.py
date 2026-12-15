from collections import OrderedDict

class LRUCache:
    """A fixed-capacity Least-Recently-Used cache with get(key) and put(key, value)."""
    def __init__(self, capacity):
        self.capacity = capacity
        self._items = OrderedDict()  # oldest use first, newest use last

    def get(self, key):
        if key not in self._items:
            return -1
        self._items.move_to_end(key)
        return self._items[key]

    def put(self, key, value):
        if self.capacity <= 0:
            return
        self._items[key] = value
        self._items.move_to_end(key)
        if len(self._items) > self.capacity:
            self._items.popitem(last=False)

    def keys(self):
        return list(self._items)

def _run(capacity, ops):
    cache = LRUCache(capacity)
    results = []
    for name, *args in ops:
        if name == "put":
            cache.put(*args)
        elif name == "get":
            results.append(cache.get(*args))
        else:
            raise ValueError(f"unknown op: {name}")
    return cache, results

def simulate(capacity, ops):
    """Drive an LRUCache through ops; return the list of results from every 'get'."""
    return _run(capacity, ops)[1]

def cache_keys(capacity, ops):
    """Run ops on a fresh LRUCache; return the remaining keys sorted ascending."""
    return sorted(_run(capacity, ops)[0].keys())
