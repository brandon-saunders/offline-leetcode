# 981. Time Based Key-Value Store

Medium

Implement `TimeMap`, a key-value store that retains historical values:

- `TimeMap()` creates an empty store.
- `set(key, value, timestamp)` records `value` for `key` at that time, returning nothing.
- `get(key, timestamp)` returns the recorded value for `key` with the largest stored timestamp **at most** the query time. Return `""` if no such record exists.

Timestamps of **all** `set` calls are strictly increasing. Queries may ask about any valid timestamp, including times earlier than prior queries.

## Examples

### Example 1
**Input:**

```text
operations = ["TimeMap","set","get","get","set","get","get"]
arguments = [[],["foo","bar",1],["foo",1],["foo",3],["foo","bar2",4],["foo",4],["foo",5]]
```

**Output:** `[null,null,"bar","bar",null,"bar2","bar2"]`

| Operation | Result | Meaning |
| --- | --- | --- |
| `TimeMap()` | `null` | Empty store |
| `set("foo","bar",1)` | `null` | Record the first value |
| `get("foo",1)` | `"bar"` | Exact-time match |
| `get("foo",3)` | `"bar"` | Latest record no later than 3 |
| `set("foo","bar2",4)` | `null` | Record a newer value |
| `get("foo",4)` | `"bar2"` | Exact-time match |
| `get("foo",5)` | `"bar2"` | Latest available record |

Here `null` denotes a constructor or method with no returned value.

## Constraints

- `1 <= len(key), len(value) <= 100`.
- Keys and values contain only lowercase English letters and digits.
- `1 <= timestamp <= 10^7`.
- Timestamps supplied to `set` are strictly increasing globally.
- There are at most `2 * 10^5` total `set` and `get` calls.

Source: [LeetCode](https://leetcode.com/problems/time-based-key-value-store/) · [public statement mirror](https://leetcode.doocs.org/en/lc/981/).
