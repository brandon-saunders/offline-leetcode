# Solution: Rotting Oranges

## Baseline
- Scan the grid once to count all `fresh` oranges (`1`) and enqueue every initially rotten orange (`2`) as minute `0`.
- While both the queue and `fresh` are non-empty, process exactly the current queue length as one simultaneous minute.
- For each popped rotten orange, rot any 4-directionally adjacent fresh orange immediately, decrement `fresh`, and enqueue it for the next minute.
- Increment `minutes` after each full layer finishes.
- Return `minutes` if `fresh == 0`, otherwise return `-1` because some fresh oranges are unreachable.

## Complexity
**Time**: O(m · n)
- The initial grid scan checks all `m · n` cells once.
- Each orange is enqueued and dequeued at most once, checking 4 neighbors in O(1) time.

```python
while queue and fresh:                  # each cell enqueued at most once
    for _ in range(len(queue)):         # one minute = one BFS layer
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):  # O(1) neighbors
            ...
```

**Space**: O(m · n)
- In the worst case (e.g., all cells are initially rotten), the BFS queue holds up to `m · n` coordinates.

```python
queue = deque()  # up to m * n rotten orange coordinates
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        minutes = 0

        # Simulate minute-by-minute by scanning the entire grid each round
        while True:
            to_rot = []
            for r in range(rows):
                for c in range(cols):
                    if grid[r][c] == 1:
                        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                            nr, nc = r + dr, c + dc
                            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 2:
                                to_rot.append((r, c))
                                break

            if not to_rot:
                break

            for r, c in to_rot:
                grid[r][c] = 2
            minutes += 1

        # Fail if any fresh orange remains unreachable
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    return -1
        return minutes

# Time:  O((m · n)²) — up to m · n minutes, each scanning all m · n cells
# Space: O(m · n) — stores the list of cells newly rotted in the current minute
```

</details>

<details>
<summary>Optimized: Multi-Source BFS</summary>

```python
from collections import deque


class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        queue = deque()
        fresh = 0

        # Seed the queue with all initially rotten oranges and count fresh ones
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        minutes = 0
        while queue and fresh:
            # Process one full BFS layer per minute
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        queue.append((nr, nc))
            minutes += 1

        return minutes if fresh == 0 else -1

# Time:  O(m · n) — initial scan plus each cell enqueued and processed at most once
# Space: O(m · n) — BFS queue holds up to m · n coordinates
```

</details>
