# Solution: Surrounded Regions

## Baseline
- An `'O'` cell survives capture if and only if it belongs to a 4-directionally connected component of `'O'` cells that touches the board's border.
- Scan all four border edges of `board`, marking every border `'O'` with a temporary sentinel `'#'` and pushing its coordinates onto a stack.
- Run iterative DFS from the stack, marking every orthogonally adjacent `'O'` cell as `'#'` on discovery so each cell is pushed at most once.
- Sweep the entire board once: flip every remaining `'O'` (unreachable from the border) to `'X'`, and restore every `'#'` back to `'O'`.

## Complexity
**Time**: O(m · n)
- Scanning the border takes O(m + n) time, and DFS visits and marks each cell at most once, examining 4 neighbors per cell in O(m · n) total time.
- The final full-board sweep inspects every cell once in O(m · n) time.

```python
while stack:                              # Each cell pushed at most once: O(m * n)
    r, c = stack.pop()
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):  # O(1) neighbors
        ...
```

**Space**: O(m · n)
- Safe cells are marked in-place on `board` using `'#'`, avoiding a separate visited matrix.
- In the worst case (an all-`'O'` board), the explicit DFS stack can hold up to O(m · n) cell coordinates.

```python
stack = []  # O(m * n) worst-case stack size
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def solve(self, board: list[list[str]]) -> None:
        rows, cols = len(board), len(board[0])
        to_capture = []

        # Independently check whether each 'O' cell can reach the border
        for r in range(rows):
            for c in range(cols):
                if board[r][c] != "O":
                    continue
                visited = {(r, c)}
                stack = [(r, c)]
                reaches_border = False
                while stack:
                    cr, cc = stack.pop()
                    if cr == 0 or cr == rows - 1 or cc == 0 or cc == cols - 1:
                        reaches_border = True
                        break
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nr, nc = cr + dr, cc + dc
                        if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O" and (nr, nc) not in visited:
                            visited.add((nr, nc))
                            stack.append((nr, nc))
                if not reaches_border:
                    to_capture.append((r, c))

        for r, c in to_capture:
            board[r][c] = "X"

# Time:  O((m · n)²) — runs a full O(m · n) search from each of up to m · n 'O' cells
# Space: O(m · n)    — stores the per-search visited set, stack, and capture list
```

</details>

<details>
<summary>Optimized: Boundary DFS</summary>

```python
class Solution:
    def solve(self, board: list[list[str]]) -> None:
        rows, cols = len(board), len(board[0])
        stack: list[tuple[int, int]] = []

        def mark(r: int, c: int) -> None:
            if board[r][c] == "O":
                board[r][c] = "#"  # Temporary marker for border-connected 'O's
                stack.append((r, c))

        # Seed DFS with all 'O' cells on the four borders
        for r in range(rows):
            mark(r, 0)
            mark(r, cols - 1)
        for c in range(cols):
            mark(0, c)
            mark(rows - 1, c)

        # Flood-fill inward from border 'O's
        while stack:
            r, c = stack.pop()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    mark(nr, nc)

        # Capture unmarked 'O's and restore safe '#' cells
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "#":
                    board[r][c] = "O"

# Time:  O(m · n) — each cell is visited at most once during DFS and once in the final sweep
# Space: O(m · n) — worst-case DFS stack size on a board filled with 'O's
```

</details>
