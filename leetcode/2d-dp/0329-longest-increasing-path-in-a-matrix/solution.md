# Solution: Longest Increasing Path in a Matrix

## Baseline
- Model the matrix as a DAG where each cell has a directed edge to every strictly larger orthogonal neighbor.
- Compute each cell's `indegree` (number of strictly smaller neighbors) and enqueue all zero-indegree cells as the first layer.
- Run Kahn's algorithm layer by layer: pop the current level, decrement each larger neighbor's indegree, and enqueue neighbors whose indegree reaches zero.
- Because the graph is acyclic, every cell is peeled in the layer equal to the longest increasing path ending at that cell.
- Return the total number of layers processed until the queue is empty.

## Complexity
**Time**: O(mn)
- Computing initial indegrees visits each of the `m × n` cells and checks at most 4 neighbors.
- During BFS, every cell is enqueued and dequeued once, and each directed edge is relaxed once, yielding O(mn) total time.

```python
while ready:
    rounds += 1
    for _ in range(len(ready)):     # Each of the m * n cells is popped once
        r, c = ready.popleft()
        for dr, dc in directions:   # O(1) — at most 4 orthogonal neighbors
            ...
```

**Space**: O(mn)
- The `indegree` grid stores one integer per cell, taking O(mn) space.
- The BFS queue holds at most O(mn) cells at once, with no recursion stack needed.

```python
incoming = [[0] * cols for _ in range(rows)]  # O(mn) indegree table
ready = deque()                               # O(mn) worst-case queue size
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        rows, cols = len(matrix), len(matrix[0])
        directions = ((-1, 0), (1, 0), (0, -1), (0, 1))

        # Explore all strictly increasing paths starting at (r, c)
        def dfs(r: int, c: int) -> int:
            best = 1
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                    best = max(best, 1 + dfs(nr, nc))
            return best

        return max(dfs(r, c) for r in range(rows) for c in range(cols))

# Time:  O(2^(m + n)) — exponential re-exploration of overlapping increasing paths
# Space: O(mn)        — worst-case recursion depth along a snake-shaped path
```

</details>

<details>
<summary>Optimized: DFS with Memoization</summary>

```python
from functools import cache


class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        rows, cols = len(matrix), len(matrix[0])
        directions = ((-1, 0), (1, 0), (0, -1), (0, 1))

        # Memoize the longest increasing path starting at (r, c)
        @cache
        def dfs(r: int, c: int) -> int:
            best = 1
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                    best = max(best, 1 + dfs(nr, nc))
            return best

        return max(dfs(r, c) for r in range(rows) for c in range(cols))

# Time:  O(mn) — each cell is computed once and inspects at most 4 neighbors
# Space: O(mn) — memoization cache and worst-case recursion stack
```

</details>

<details>
<summary>Optimized: Topological Sort (Kahn's Algorithm)</summary>

```python
from collections import deque


class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        rows, cols = len(matrix), len(matrix[0])
        directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
        # incoming[r][c] = number of strictly smaller orthogonal neighbors
        incoming = [[0] * cols for _ in range(rows)]
        ready = deque()

        for r in range(rows):
            for c in range(cols):
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] < matrix[r][c]:
                        incoming[r][c] += 1
                if incoming[r][c] == 0:
                    ready.append((r, c))

        # Peel one topological layer per round; total rounds equals longest path length
        rounds = 0
        while ready:
            rounds += 1
            for _ in range(len(ready)):
                r, c = ready.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                        incoming[nr][nc] -= 1
                        if incoming[nr][nc] == 0:
                            ready.append((nr, nc))

        return rounds

# Time:  O(mn) — every cell and its at most 4 edges are processed a constant number of times
# Space: O(mn) — stores the indegree grid and BFS queue without recursion
```

</details>
