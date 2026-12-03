# Solution: LRU Cache

## Baseline
- Store a hash map from `key` to doubly linked list node for O(1) lookup, and maintain all nodes in a doubly linked list ordered from least recent to most recent.
- Use a circular sentinel node `root` (or head/tail sentinels) so attaching at the most recent end (`root.prev`) and detaching from the least recent end (`root.next`) need no null checks.
- On `get(key)`, return `-1` on a miss; on a hit, detach the node, reattach it as most recent, and return its value.
- On `put(key, value)`, update and refresh an existing node, or insert a new node at the most recent end and evict `root.next` if size exceeds `capacity`.

## Complexity
**Time**: O(1)
- Both `get` and `put` perform a constant number of hash map lookups/updates and pointer rewirings, giving O(1) average time per operation.

```python
def _refresh(self, node: _Node) -> None:
    self._detach(node)          # O(1) pointer updates
    self._append_recent(node)   # O(1) pointer updates
```

**Space**: O(c)
- Where `c` is `capacity`, the hash map and doubly linked list store at most `c` entries at any time.

```python
self._nodes: dict[int, _Node] = {}  # at most capacity entries
```

## Code
<details>
<summary>Brute Force</summary>

```python
class LRUCache:
    def __init__(self, capacity: int):
        self._capacity = capacity
        self._values: dict[int, int] = {}
        self._order: list[int] = []  # oldest at index 0, newest at the end

    def get(self, key: int) -> int:
        if key not in self._values:
            return -1
        # Move key to the most recent position
        self._order.remove(key)
        self._order.append(key)
        return self._values[key]

    def put(self, key: int, value: int) -> None:
        if key in self._values:
            self._values[key] = value
            self._order.remove(key)
            self._order.append(key)
            return

        if len(self._values) == self._capacity:
            oldest = self._order.pop(0)
            del self._values[oldest]

        self._values[key] = value
        self._order.append(key)

# Time:  O(c) per get/put — list.remove and list.pop(0) scan/shift up to capacity items
# Space: O(c) — stores up to capacity keys and values
```

</details>

<details>
<summary>Optimized: OrderedDict</summary>

```python
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int):
        self._capacity = capacity
        self._cache: OrderedDict[int, int] = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self._cache:
            return -1
        # Mark key as most recently used
        self._cache.move_to_end(key)
        return self._cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self._cache:
            self._cache.move_to_end(key)
        self._cache[key] = value
        # Evict least recently used item from the front if over capacity
        if len(self._cache) > self._capacity:
            self._cache.popitem(last=False)

# Time:  O(1) average per get/put — OrderedDict uses a hash map + doubly linked list internally
# Space: O(c) — stores at most capacity entries
```

</details>

<details>
<summary>Optimized: Hash Map + Doubly Linked List</summary>

```python
class _Node:
    def __init__(self, key: int = 0, value: int = 0):
        self.key = key
        self.value = value
        self.prev = self
        self.next = self


class LRUCache:
    def __init__(self, capacity: int):
        self._capacity = capacity
        self._nodes: dict[int, _Node] = {}
        self._root = _Node()  # circular sentinel: root.next is LRU, root.prev is MRU

    def _detach(self, node: _Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _append_recent(self, node: _Node) -> None:
        previous = self._root.prev
        node.prev = previous
        node.next = self._root
        previous.next = node
        self._root.prev = node

    def _refresh(self, node: _Node) -> None:
        self._detach(node)
        self._append_recent(node)

    def get(self, key: int) -> int:
        node = self._nodes.get(key)
        if node is None:
            return -1
        self._refresh(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        node = self._nodes.get(key)
        if node is not None:
            node.value = value
            self._refresh(node)
            return

        node = _Node(key, value)
        self._nodes[key] = node
        self._append_recent(node)

        # Evict the least recently used node if capacity is exceeded
        if len(self._nodes) > self._capacity:
            oldest = self._root.next
            self._detach(oldest)
            del self._nodes[oldest.key]

# Time:  O(1) average per get/put — constant hash map and linked list pointer operations
# Space: O(c) — stores at most capacity nodes in the hash map and doubly linked list
```

</details>
