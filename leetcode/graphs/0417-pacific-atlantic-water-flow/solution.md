# Solution: Pacific Atlantic Water Flow

## Baseline
- Instead of flowing downhill from every cell, reverse the edges and search uphill (to neighbors with height `>=` current height) starting from the ocean borders.
- Run one DFS/BFS seeded with all Pacific border cells (top row and left column) to find every cell that can drain into the Pacific.
- Run a second DFS/BFS seeded with all Atlantic border cells (bottom row and right column) to find every cell that can drain into the Atlantic.
- Each search uses a visited set so equal-height plateaus do not cause infinite loops.
- Return all coordinates present in the intersection of both reachable sets.

## Complexity
**Time**: O(m · n)
- Each of the two traversals visits every cell at most once and checks 4 orthogonal neighbors.
- Building the final intersection scans the `m · n` grid cells once with O(1) set lookups.

```python
while stack:                                            # each cell popped at most once per ocean
    row, column = stack.pop()
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):   # O(1) neighbor checks
        ...
```

**Space**: O(m · n)
- The `pacific` and `atlantic` visited sets and traversal stacks each hold at most `m · n` coordinates.
- The output list can also contain up to `m · n` coordinates (excluding output, auxiliary space is still O(m · n)).

```python
seen = set(starts)      # up to O(m * n) visited coordinates
stack = list(seen)      # up to O(m * n) traversal stack
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        rows, cols = len(heights), len(heights[0])
        result = []

        # From each cell, DFS downhill to check whether both ocean borders are reachable
        for r in range(rows):
            for c in range(cols):
                reach_pac = reach_atl = False
                seen = {(r, c)}
                stack = [(r, c)]
                while stack and not (reach_pac and reach_atl):
                    cr, cc = stack.pop()
                    if cr == 0 or cc == 0:
                        reach_pac = True
                    if cr == rows - 1 or cc == cols - 1:
                        reach_atl = True
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nr, nc = cr + dr, cc + dc
                        if (0 <= nr < rows and 0 <= nc < cols
                                and (nr, nc) not in seen
                                and heights[nr][nc] <= heights[cr][cc]):
                            seen.add((nr, nc))
                            stack.append((nr, nc))
                if reach_pac and reach_atl:
                    result.append([r, c])

        return result

# Time:  O((m * n)²) — each of m * n cells may traverse the entire grid downhill
# Space: O(m * n)    — visited set and stack per traversal (excluding output)
```

</details>

<details>
<summary>Optimized: Reverse DFS from Ocean Borders</summary>

```python
class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        rows, columns = len(heights), len(heights[0])

        def reachable(starts: list[tuple[int, int]]) -> set[tuple[int, int]]:
            seen = set(starts)
            stack = list(seen)
            while stack:
                row, column = stack.pop()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = row + dr, column + dc
                    # Move uphill or level (reverse of legal downhill water flow)
                    if (0 <= nr < rows and 0 <= nc < columns
                            and (nr, nc) not in seen
                            and heights[nr][nc] >= heights[row][column]):
                        seen.add((nr, nc))
                        stack.append((nr, nc))
            return seen

        pacific = reachable(
            [(0, c) for c in range(columns)] + [(r, 0) for r in range(rows)]
        )
        atlantic = reachable(
            [(rows - 1, c) for c in range(columns)]
            + [(r, columns - 1) for r in range(rows)]
        )

        # Cells reachable from both oceans can flow to both
        return [
            [r, c]
            for r in range(rows)
            for c in range(columns)
            if (r, c) in pacific and (r, c) in atlantic
        ]

# Time:  O(m * n) — two linear grid traversals plus one O(m * n) intersection pass
# Space: O(m * n) — visited sets and traversal stacks (excluding output)
```

</details>
