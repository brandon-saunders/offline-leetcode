# Solution: Number of Islands

## Baseline
- Treat each `'1'` cell as a vertex connected to its 4 orthogonal `'1'` neighbors, so each island corresponds to one connected component.
- Maintain a boolean `seen` matrix of the same dimensions as `grid` (or mark `'1'` cells as `'0'` in-place if mutating the input is allowed).
- Scan the grid in row-major order; whenever an unvisited `'1'` cell is encountered, increment `islands` by one.
- Run an iterative DFS (or BFS) from that cell to flood-fill its entire connected component, marking neighbors as visited on discovery so each cell is queued at most once.
- Return `islands` after the full grid scan completes.

## Complexity
**Time**: O(m · n)
- The outer loops inspect each of the `m · n` cells once.
- Every land cell is pushed onto the DFS stack at most once and checks 4 orthogonal neighbors, contributing O(m · n) total traversal work.

```python
for r in range(rows):                         # O(m * n) grid scan
    for c in range(cols):
        if grid[r][c] == "1" and not seen[r][c]:
            # Each land cell enters stack at most once across entire run
            ...
```

**Space**: O(m · n)
- The `seen` boolean matrix takes O(m · n) space, and the DFS stack can hold up to O(m · n) cells on an all-land grid.
- If mutating `grid` in-place is permitted, BFS reduces auxiliary space to O(min(m, n)) for the queue frontier.

```python
seen = [[False] * cols for _ in range(rows)]  # O(m * n) visited matrix
stack = [(r, c)]                              # O(m * n) worst-case stack
```

## Code
<details>
<summary>Optimized: Iterative DFS</summary>

```python
class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        seen = [[False] * cols for _ in range(rows)]
        islands = 0

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] != "1" or seen[row][col]:
                    continue
                islands += 1
                seen[row][col] = True
                stack = [(row, col)]
                # Flood-fill all orthogonally connected land cells in this island
                while stack:
                    r, c = stack.pop()
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nr, nc = r + dr, c + dc
                        if (0 <= nr < rows and 0 <= nc < cols
                                and grid[nr][nc] == "1" and not seen[nr][nc]):
                            seen[nr][nc] = True
                            stack.append((nr, nc))

        return islands

# Time:  O(m · n) — each cell is scanned once and each land cell is popped at most once
# Space: O(m · n) — visited matrix and worst-case DFS stack size
```

</details>

<details>
<summary>Optimized: BFS (In-Place)</summary>

```python
from collections import deque


class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        islands = 0

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] != "1":
                    continue
                islands += 1
                # Sink the land cell in-place to mark it visited
                grid[row][col] = "0"
                queue = deque([(row, col)])
                while queue:
                    r, c = queue.popleft()
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                            grid[nr][nc] = "0"
                            queue.append((nr, nc))

        return islands

# Time:  O(m · n)        — each cell is visited at most once
# Space: O(min(m, n))    — BFS frontier grows at most along the shorter grid diagonal
```

</details>

## Bonus
### Union-Find (Disjoint Set Union)
- Model each `'1'` cell as its own disjoint set and increment `islands` as each land cell is added during a row-major scan.
- Whenever a land cell is adjacent to an already-processed top or left land neighbor, union their sets and decrement `islands` if they belonged to different components.
- Path halving in `find` and union by rank keep each merge nearly constant time without mutating `grid`.

**Time**: O(m · n · α(m · n)) — near-linear with path compression and union by rank
**Space**: O(m · n) — parent and rank maps for all land cells

<details>
<summary>Union-Find (Disjoint Set Union)</summary>

```python
class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        parent: dict[int, int] = {}
        rank: dict[int, int] = {}
        islands = 0

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # Path compression
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            nonlocal islands
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if rank[ra] < rank[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            if rank[ra] == rank[rb]:
                rank[ra] += 1
            islands -= 1

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != "1":
                    continue
                idx = r * cols + c
                parent[idx] = idx
                rank[idx] = 0
                islands += 1
                # Merge with already-processed top and left land neighbors
                if r > 0 and grid[r - 1][c] == "1":
                    union(idx, (r - 1) * cols + c)
                if c > 0 and grid[r][c - 1] == "1":
                    union(idx, r * cols + (c - 1))

        return islands

# Time:  O(m · n · α(m · n)) — near-linear with path compression and union by rank
# Space: O(m · n)            — parent and rank maps for all land cells
```

</details>
