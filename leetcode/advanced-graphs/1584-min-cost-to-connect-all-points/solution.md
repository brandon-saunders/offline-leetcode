# Solution: Min Cost to Connect All Points

## Baseline
- Connecting all `n` points with minimum total Manhattan distance is a Minimum Spanning Tree (MST) problem on a complete graph of `n` vertices.
- Use dense Prim's algorithm to avoid materializing all O(n²) edges in memory.
- Maintain `min_dist[v]`, the cheapest edge connecting each unvisited point `v` to the current MST, starting with `min_dist[0] = 0`.
- In each of `n` rounds, linearly scan unvisited points to pick the one with the smallest `min_dist`, add its cost to the total, and mark it visited.
- Update `min_dist[v]` for every remaining unvisited point `v` using its Manhattan distance to the newly added point.

## Complexity
**Time**: O(n²)
- The algorithm runs `n` rounds to add all `n` points to the MST.
- Each round performs an O(n) linear scan to pick the next closest point and an O(n) pass to update `min_dist` for remaining points.

```python
for _ in range(n):                        # n rounds
    u = min(..., key=min_dist.__getitem__)  # O(n) scan for closest node
    for v in range(n):                    # O(n) distance updates
        ...
```

**Space**: O(n)
- Only two length-`n` arrays (`visited` and `min_dist`) are stored, avoiding an O(n²) edge list or priority queue.

```python
visited = [False] * n         # O(n)
min_dist = [float("inf")] * n # O(n)
```

## Code
<details>
<summary>Optimized: Kruskal's Algorithm (Union-Find)</summary>

```python
class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        # Generate all pairwise Manhattan edges
        edges = []
        for i in range(n):
            xi, yi = points[i]
            for j in range(i + 1, n):
                xj, yj = points[j]
                edges.append((abs(xi - xj) + abs(yi - yj), i, j))
        edges.sort()

        parent = list(range(n))
        rank = [0] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        total = 0
        used = 0
        # Greedily add the shortest edge that does not form a cycle
        for cost, u, v in edges:
            ru, rv = find(u), find(v)
            if ru != rv:
                if rank[ru] < rank[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                if rank[ru] == rank[rv]:
                    rank[ru] += 1
                total += cost
                used += 1
                if used == n - 1:
                    break

        return total

# Time:  O(n² log n) — generates and sorts O(n²) edges
# Space: O(n²) — stores all pairwise edges
```

</details>

<details>
<summary>Optimized: Dense Prim's Algorithm</summary>

```python
class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        visited = [False] * n
        min_dist = [float("inf")] * n
        min_dist[0] = 0
        total = 0

        for _ in range(n):
            # Pick the unvisited point closest to the growing MST
            u = min((v for v in range(n) if not visited[v]), key=min_dist.__getitem__)
            visited[u] = True
            total += min_dist[u]

            # Relax distances to all remaining unvisited points
            ux, uy = points[u]
            for v, (vx, vy) in enumerate(points):
                if not visited[v]:
                    dist = abs(ux - vx) + abs(uy - vy)
                    if dist < min_dist[v]:
                        min_dist[v] = dist

        return total

# Time:  O(n²) — n rounds of O(n) selection and O(n) relaxation
# Space: O(n) — tracks only visited flags and minimum edge distances
```

</details>
