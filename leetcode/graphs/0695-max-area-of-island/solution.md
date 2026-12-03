# Solution: Max Area of Island

## Baseline
- Scan every cell in the grid and start a flood fill whenever you encounter an unvisited land cell (`1`).
- Use an explicit stack for iterative DFS (or recursion) to explore all 4-directionally connected land cells in that island.
- Mark each land cell as visited immediately when discovered so it is counted at most once.
- Increment the island's area for each popped cell and update the global maximum when the island finishes.
- Return the largest island area found, or `0` if the grid contains no land.

## Complexity
**Time**: O(m · n)
- The outer loops inspect each of the `m · n` cells once.
- Each land cell is pushed onto and popped from the stack at most once, checking 4 neighbors in O(1) time.

```python
for row in range(rows):                         # m rows
    for col in range(cols):                     # n cols
        while pending:                          # each land cell popped at most once
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):  # O(1) neighbors
                ...
```

**Space**: O(m · n)
- In the worst case (an all-land grid), the `seen` set and explicit DFS stack store up to O(m · n) coordinates.

```python
seen = set()     # up to m * n visited land coordinates
pending = []     # explicit DFS stack, up to m * n cells
```

## Code
<details>
<summary>Optimized: Recursive DFS</summary>

```python
class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        seen = set()

        def dfs(r: int, c: int) -> int:
            # Stop if out of bounds, water, or already visited
            if not (0 <= r < rows and 0 <= c < cols) or grid[r][c] == 0 or (r, c) in seen:
                return 0
            seen.add((r, c))
            # Count this cell plus all 4-directionally connected land cells
            return 1 + dfs(r + 1, c) + dfs(r - 1, c) + dfs(r, c + 1) + dfs(r, c - 1)

        largest = 0
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1 and (row, col) not in seen:
                    largest = max(largest, dfs(row, col))
        return largest

# Time:  O(m · n) — each cell is visited at most once
# Space: O(m · n) — visited set and recursion stack can hold all cells in an all-land grid
```

</details>

<details>
<summary>Optimized: Iterative DFS</summary>

```python
class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        seen = set()
        largest = 0

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 0 or (row, col) in seen:
                    continue

                # Start an iterative flood fill from this newly discovered island
                seen.add((row, col))
                pending = [(row, col)]
                area = 0

                while pending:
                    r, c = pending.pop()
                    area += 1
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nr, nc = r + dr, c + dc
                        if (0 <= nr < rows and 0 <= nc < cols
                                and grid[nr][nc] == 1 and (nr, nc) not in seen):
                            # Mark on discovery to avoid pushing duplicates
                            seen.add((nr, nc))
                            pending.append((nr, nc))

                largest = max(largest, area)

        return largest

# Time:  O(m · n) — each cell is scanned once and each land cell is processed once
# Space: O(m · n) — visited set and explicit stack store up to m · n coordinates
```

</details>
