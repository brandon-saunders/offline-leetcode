# 133. Clone Graph

Medium

Given a node in a connected undirected graph, return the corresponding node in a **deep copy** of that graph. Each supplied `Node` has an integer `val` and a list `neighbors` of adjacent nodes. All returned nodes and neighbor lists must be independent of the originals, while preserving values and connections. If the input is `None`, return `None`.

Examples use adjacency lists: row `i - 1` lists the neighbors of the node with value `i`. The supplied input node has value 1. Neighbor order is not significant.

## Examples

### Example 1
**Input:** `adjList = [[2,4],[1,3],[2,4],[1,3]]`

**Output:** `[[2,4],[1,3],[2,4],[1,3]]`

**Explanation:** Four nodes form the cycle `1—2—3—4—1`. The output describes new nodes, not the original objects.

```mermaid
flowchart LR
    v1["1"] --- v2["2"]
    v2 --- v3["3"]
    v3 --- v4["4"]
    v4 --- v1
```

### Example 2
**Input:** `adjList = [[]]`

**Output:** `[[]]`

**Explanation:** One node, value 1, with no neighbors.

### Example 3
**Input:** `adjList = []`

**Output:** `[]`

**Explanation:** There is no input node.

## Constraints

- There are between 0 and 100 nodes.
- Node values are distinct integers from 1 through 100.
- There are no self-loops or repeated edges.
- Every node is reachable from the supplied node when the graph is nonempty.

---

Sources: [LeetCode](https://leetcode.com/problems/clone-graph/) · [public statement mirror](https://leetcode.doocs.org/en/lc/133/). Statement and examples verified against the pinned public mirror.
