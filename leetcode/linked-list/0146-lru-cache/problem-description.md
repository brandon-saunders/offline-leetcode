# 146. LRU Cache

Medium

Implement a cache that stores integer keys and values. When the cache needs to make room, it removes the entry used least recently. A successful lookup, an update, and a new insertion all count as using an entry. A failed lookup does not change the cache.

- `LRUCache(capacity)` starts with an empty cache that holds at most `capacity` entries.
- `get(key)` returns the stored value, or `-1` if the key is absent.
- `put(key, value)` updates an existing key or inserts a new entry. If inserting would exceed `capacity`, evict the least recently used entry. `put` does not return a value.

Both `get` and `put` must run in `O(1)` average time.

### Example 1

**Input:**

```text
["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
[[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]
```

**Output:** `[null, null, null, 1, null, -1, null, -1, 3, 4]`

**Explanation:** `null` represents an operation with no return value.

| Operation | Result | What happens |
| --- | --- | --- |
| `LRUCache(2)` | `null` | Start with room for two entries. |
| `put(1, 1)` | `null` | Store key `1`. |
| `put(2, 2)` | `null` | Store key `2`. |
| `get(1)` | `1` | Use key `1`, making key `2` the oldest. |
| `put(3, 3)` | `null` | Store key `3` and evict key `2`. |
| `get(2)` | `-1` | Key `2` is absent. |
| `put(4, 4)` | `null` | Store key `4` and evict key `1`. |
| `get(1)` | `-1` | Key `1` is absent. |
| `get(3)` | `3` | Use key `3`. |
| `get(4)` | `4` | Use key `4`. |

### Constraints

- `1 <= capacity <= 3,000`.
- `0 <= key <= 10,000`.
- `0 <= value <= 100,000`.
- There are at most `200,000` calls to `get` and `put` combined.

<!-- Sources: https://leetcode.com/problems/lru-cache/ ; https://leetcode.doocs.org/en/lc/146/ -->
