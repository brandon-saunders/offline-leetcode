# 684. Redundant Connection

Medium

An undirected graph began as a tree on vertices `1` through `n`. One extra edge between different vertices was added; it was not already present. The resulting graph is given by `edges`, which contains `n` pairs.

Return an edge whose removal would restore a tree containing all `n` vertices. If more than one edge works, return the one appearing **last in the input list**, preserving its endpoint values.

## Examples

### Example 1
**Input:** `edges = [[1,2],[1,3],[2,3]]`

**Output:** `[2,3]`

**Explanation:** The three vertices form a cycle. Each edge could be removed, so choose the last listed edge.

### Example 2
**Input:** `edges = [[1,2],[2,3],[3,4],[1,4],[1,5]]`

**Output:** `[1,4]`

**Explanation:** The cycle is `1—2—3—4—1`. The final input edge `[1,5]` is a branch, not a removable cycle edge.

## Constraints

- `n == len(edges)` and `3 <= n <= 1000`.
- Each pair `[a,b]` satisfies `1 <= a < b <= n`.
- There are no repeated edges.
- The graph is connected and consists of a tree plus one extra edge.

---

Sources: [LeetCode](https://leetcode.com/problems/redundant-connection/) · [public statement mirror](https://leetcode.doocs.org/en/lc/684/). Statement and examples verified against the pinned public mirror.
