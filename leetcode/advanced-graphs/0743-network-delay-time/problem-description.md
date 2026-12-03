# 743. Network Delay Time

Medium

There are `n` nodes labeled `1` through `n`. Each entry `[u, v, w]` in `times` is a directed edge that takes `w` time units to traverse.

A signal starts at node `k` at time zero and can propagate along all outgoing edges. Return the earliest time at which every node has received it. If some node cannot receive it, return `-1`.

## Example 1

**Input:** `times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2`

**Output:** `2`

**Explanation:** Nodes 1 and 3 receive the signal at time 1; node 4 receives it at time 2.

| Directed link | Travel time |
| --- | ---: |
| 2 → 1 | 1 |
| 2 → 3 | 1 |
| 3 → 4 | 1 |

```mermaid
flowchart LR
    start["2 (start)"] -->|1| v1["1"]
    start -->|1| v3["3"]
    v3 -->|1| v4["4"]
```

## Example 2

**Input:** `times = [[1,2,1]], n = 2, k = 1`

**Output:** `1`

## Example 3

**Input:** `times = [[1,2,1]], n = 2, k = 2`

**Output:** `-1`

**Explanation:** The edge cannot be traversed from node 2 to node 1.

## Constraints

- `1 <= k <= n <= 100`.
- `1 <= len(times) <= 6000`; every entry has three integers.
- `1 <= u, v <= n`, and `u != v`.
- `0 <= w <= 100`.
- Each ordered pair `(u, v)` occurs at most once.

Source: [LeetCode](https://leetcode.com/problems/network-delay-time/) · [public statement mirror](https://leetcode.doocs.org/en/lc/743/).
