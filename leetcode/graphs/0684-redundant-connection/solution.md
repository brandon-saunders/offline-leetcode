# Solution: Redundant Connection

## Baseline
- Maintain connected components using a Disjoint Set Union (Union-Find) structure with path compression and union by size.
- Process the edges in their given input order.
- For each edge `[a, b]`, find the root representatives of `a` and `b`.
- If both endpoints already share the same root, a path between them already exists, so `[a, b]` closes the unique cycle and is the latest removable edge—return it immediately.
- Otherwise, merge the two components by attaching the smaller tree under the larger tree's root.

## Complexity
**Time**: O(n · α(n))
- Initializing `parent` and `size` takes O(n) time for `n = len(edges)` vertices.
- Processing `n` edges performs at most `2n` `find` and `n` `union` operations, each taking O(α(n)) amortized time where α is the inverse Ackermann function.

```python
for a, b in edges:              # n edges
    left, right = root(a), root(b)  # O(α(n)) amortized with path compression + union by size
    if left == right:
        return [a, b]
```

**Space**: O(n)
- The `parent` and `size` arrays each store `n + 1` integers for 1-indexed vertices.

```python
parent = list(range(len(edges) + 1))    # O(n)
size = [1] * len(parent)                # O(n)
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        n = len(edges)
        neighbors = [[] for _ in range(n + 1)]

        def is_connected(start: int, target: int) -> bool:
            seen = {start}
            stack = [start]
            while stack:
                node = stack.pop()
                if node == target:
                    return True
                for nxt in neighbors[node]:
                    if nxt not in seen:
                        seen.add(nxt)
                        stack.append(nxt)
            return False

        # Add edges in order; the first edge whose endpoints are already connected closes the cycle
        for a, b in edges:
            if is_connected(a, b):
                return [a, b]
            neighbors[a].append(b)
            neighbors[b].append(a)

        return []

# Time:  O(n²) — runs an O(n) DFS connectivity check before inserting each of n edges
# Space: O(n)  — stores adjacency list of up to n edges, visited set, and DFS stack
```

</details>

<details>
<summary>Optimized: Union-Find (Disjoint Set)</summary>

```python
class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        # 1-indexed vertices from 1 to n
        parent = list(range(len(edges) + 1))
        size = [1] * len(parent)

        def root(node: int) -> int:
            while parent[node] != node:
                parent[node] = parent[parent[node]]  # Path halving
                node = parent[node]
            return node

        for a, b in edges:
            left, right = root(a), root(b)
            if left == right:
                return [a, b]  # Endpoints are already connected; this edge closes the cycle
            # Union by size
            if size[left] < size[right]:
                left, right = right, left
            parent[right] = left
            size[left] += size[right]

        return []

# Time:  O(n * α(n)) — n edges processed with path compression and union by size
# Space: O(n)        — parent and size arrays for n + 1 entries
```

</details>
