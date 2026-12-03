# Solution: Time Based Key-Value Store

## Baseline
- Map each `key` to a list of `(timestamp, value)` pairs in a hash map.
- Because `set` timestamps are strictly increasing, append new pairs in O(1) time while keeping each key's list sorted by timestamp.
- On `get(key, timestamp)`, binary-search the key's list for the first index whose timestamp is strictly greater than `timestamp`.
- Return the value at the immediately preceding index `left - 1`, or `""` if `left == 0` (meaning no timestamp `<= query` exists).

## Complexity
**Time**: O(1) for `set`, O(log m) for `get`
- `set` performs a hash-map lookup and list append in amortized O(1) time.
- `get` performs a binary search over the `m` stored entries for `key`, taking O(log m) time.

```python
while left < right:              # O(log m) binary search on key's history
    mid = (left + right) // 2
    if records[mid][0] <= timestamp:
        left = mid + 1
    else:
        right = mid
```

**Space**: O(N)
- Across `N` calls to `set`, each `(timestamp, value)` entry is stored once in the hash map, using O(N) space total.
- Each `get` call uses O(1) auxiliary space.

```python
self.history: dict[str, list[tuple[int, str]]] = {}  # O(N) total entries across all set calls
```

## Code
<details>
<summary>Brute Force</summary>

```python
class TimeMap:
    def __init__(self):
        self.history: dict[str, list[tuple[int, str]]] = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        # Timestamps are strictly increasing, so append preserves chronological order
        self.history.setdefault(key, []).append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        # Scan backward from the latest entry to find the largest timestamp <= query
        records = self.history.get(key, [])
        for ts, val in reversed(records):
            if ts <= timestamp:
                return val
        return ""

# Time:  O(1) set, O(m) get — linear scan over up to m entries for the queried key
# Space: O(N)               — stores all N set entries across all keys
```

</details>

<details>
<summary>Optimized: Hash Map + Binary Search</summary>

```python
class TimeMap:
    def __init__(self):
        self.history: dict[str, list[tuple[int, str]]] = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        # Append directly since timestamps are strictly increasing
        self.history.setdefault(key, []).append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        records = self.history.get(key, [])
        left, right = 0, len(records)

        # Find the first index with record timestamp > query timestamp
        while left < right:
            mid = (left + right) // 2
            if records[mid][0] <= timestamp:
                left = mid + 1
            else:
                right = mid

        # The entry just before left has the largest timestamp <= query
        return records[left - 1][1] if left else ""

# Time:  O(1) set, O(log m) get — amortized O(1) append and O(log m) binary search per key
# Space: O(N)                   — stores all N set entries across all keys
```

</details>
