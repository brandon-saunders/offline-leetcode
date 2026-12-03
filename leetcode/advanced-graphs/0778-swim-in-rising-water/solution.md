# Solution: Swim in Rising Water

## Baseline
- The earliest time a path can be traversed is the maximum elevation among all cells on that path.
- Run a modified Dijkstra's algorithm on the `n × n` grid using a min-heap of `(required_time, r, c)` starting from `(grid[0][0], 0, 0)`.
- Track `best[r][c]` as the smallest known required water level to reach `(r, c)`, skipping stale heap entries where `time != best[r][c]`.
- When expanding a cell, relax each 4-directional neighbor with `candidate = max(time, grid[nr][nc])` and push it if it strictly improves `best[nr][nc]`.
- Return `time` the moment `(n - 1, n - 1)` is popped from the heap.

## Complexity
**Time**: O(n² log n)
- The grid has `n²` cells and at most `4n²` neighbor edges.
- Each cell/edge relaxation triggers at most O(n²) heap operations, each costing O(log n²) = O(log n).

```python
while heap:                                  # Up to O(n²) pops -> O(n² log n)
    time, r, c = heappop(heap)
    if time != best[r][c]:
        continue
    if (r, c) == (n - 1, n - 1):
        return time
    for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
        if 0 <= nr < n and 0 <= nc < n:
            candidate = max(time, grid[nr][nc])
            if candidate < best[nr][nc]:
                best[nr][nc] = candidate
                heappush(heap, (candidate, nr, nc))
```

**Space**: O(n²)
- The `best` grid stores `n²` entries and the min-heap holds up to O(n²) entries.

```python
best = [[float("inf")] * n for _ in range(n)]  # O(n²) best water levels
heap = [(grid[0][0], 0, 0)]                    # O(n²) worst-case heap size
```

## Code
<details>
<summary>Brute Force</summary>

```python
from collections import deque


class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        n = len(grid)

        def can_reach(level: int) -> bool:
            if grid[0][0] > level:
                return False
            visited = {(0, 0)}
            queue = deque([(0, 0)])
            while queue:
                r, c = queue.popleft()
                if (r, c) == (n - 1, n - 1):
                    return True
                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in visited and grid[nr][nc] <= level:
                        visited.add((nr, nc))
                        queue.append((nr, nc))
            return False

        # Linearly test every possible water level from start elevation to n² - 1
        for level in range(max(grid[0][0], grid[n - 1][n - 1]), n * n):
            if can_reach(level):
                return level

        return n * n - 1

# Time:  O(n⁴) — tries up to O(n²) water levels, each running an O(n²) BFS
# Space: O(n²) — stores visited set and BFS queue
```

</details>

<details>
<summary>Optimized: Binary Search + BFS</summary>

```python
from collections import deque


class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        n = len(grid)

        def can_reach(level: int) -> bool:
            visited = {(0, 0)}
            queue = deque([(0, 0)])
            while queue:
                r, c = queue.popleft()
                if (r, c) == (n - 1, n - 1):
                    return True
                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in visited and grid[nr][nc] <= level:
                        visited.add((nr, nc))
                        queue.append((nr, nc))
            return False

        # Reachability is monotonic in water level, so binary search the minimum feasible level
        lo = max(grid[0][0], grid[n - 1][n - 1])
        hi = n * n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if can_reach(mid):
                hi = mid
            else:
                lo = mid + 1

        return lo

# Time:  O(n² log n) — O(log n²) = O(log n) binary search steps, each running an O(n²) BFS
# Space: O(n²)       — stores visited set and BFS queue
```

</details>

<details>
<summary>Optimized: Dijkstra's Algorithm</summary>

```python
from heapq import heappop, heappush


class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        n = len(grid)
        best = [[float("inf")] * n for _ in range(n)]
        best[0][0] = grid[0][0]
        heap = [(grid[0][0], 0, 0)]

        while heap:
            time, r, c = heappop(heap)
            # Ignore stale entries superseded by a lower-elevation route
            if time != best[r][c]:
                continue
            if (r, c) == (n - 1, n - 1):
                return time
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < n and 0 <= nc < n:
                    candidate = max(time, grid[nr][nc])
                    if candidate < best[nr][nc]:
                        best[nr][nc] = candidate
                        heappush(heap, (candidate, nr, nc))

        raise AssertionError("A full grid is connected")

# Time:  O(n² log n) — relaxes O(n²) grid edges with O(log n²) = O(log n) heap operations
# Space: O(n²)       — stores the best-time grid and min-heap
```

</details>
