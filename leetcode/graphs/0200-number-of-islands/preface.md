# Preface: 200. Number of Islands

> **Topic:** `graphs` · **Difficulty:** Medium · **Core Pattern:** Grid Connected Components (DFS / BFS Flood-Fill)

---

## 1. Prerequisites & Core Concepts

### Implicit Grid Graph & Connected Components
- **What it is:** Interpreting a 2D binary grid as an undirected graph where every `"1"` (land) cell is a vertex and edges connect pairs of `"1"` cells that share a horizontal or vertical edge (4-directional adjacency). Each island is a maximal **connected component** of `"1"` vertices.
- **How it works:** Scan the grid cell by cell. Whenever you encounter an unvisited `"1"`, you have discovered a brand-new island: increment the count and launch a flood-fill (iterative DFS or BFS) to mark every land cell reachable from it so the entire island is counted exactly once.
- **Key operations & costs:**
  - Grid cell inspection + 4-neighbor check: $O(1)$ per cell
  - Total traversal across all islands (each cell visited at most once): $O(m \cdot n)$ time
  - Auxiliary space: $O(m \cdot n)$ with a separate `seen` matrix (or iterative DFS stack); $O(\min(m, n))$ with in-place BFS sinking
- **Python toolkit:**
```python
from collections import deque
```
  - `deque([(row, col)])` powers the BFS variant with $O(1)$ `popleft()` / `append()`; for iterative DFS, a built-in `list` stack (`stack.append(...)`, `stack.pop()`) needs no import at all.
  - Initialize an independent 2D visited grid with `[[False] * cols for _ in range(rows)]` — never `[[False] * cols] * rows`, which aliases every row to the same list!
  - Use a direction tuple `((1, 0), (-1, 0), (0, 1), (0, -1))` for clean 4-directional neighbor generation.

---

## 2. Problem Reframing
- **In plain English:** Given a 2D map of land (`"1"`) and water (`"0"`), count how many distinct connected clusters of land exist, where land cells connect only up, down, left, or right (never diagonally).
- **Input → Output:** Given an `m x n` grid of single-character strings `"0"` and `"1"`, return an integer equal to the number of 4-directionally connected `"1"` components (returning `0` if all cells are `"0"`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Count the islands... connected horizontally or vertically, not diagonally" | Classic **connected components** counting on a 4-directional implicit grid graph |
| `1 <= m, n <= 300` (up to `90,000` cells) | Linear $O(m \cdot n)$ scan + flood-fill easily passes; a snake of `90,000` land cells would overflow Python's default recursion stack (~1000), so prefer **iterative DFS** or **BFS** |
| Cells are strings `"1"` / `"0"` (not integers `1` / `0`) | Compare against `"1"` explicitly; remember whether mutating `grid` in-place is acceptable or a separate `seen` matrix is preferred |

**What this rules out:**
- **Single-pass DP / checking only top and left neighbors:** Two separate land branches can look disconnected while scanning top-to-bottom and later merge into one U-shaped island — simple counting without merging or flood-fill overcounts.
- **Dijkstra / Weighted Shortest Path:** There are no weights or distances to minimize; pure reachability (DFS, BFS, or Union-Find) is sufficient.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (top/left neighbor check without merging):** Scan row-by-row and increment `islands` whenever `grid[r][c] == "1"` and neither the top cell `(r-1, c)` nor the left cell `(r, c-1)` is `"1"`.
- **Counterexample:** Consider a 2-row U-shaped island:
  ```text
  Row 0: 1 0 1
  Row 1: 1 1 1
  ```
  - `(0, 0)` has no top/left `"1"` → `islands = 1`.
  - `(0, 2)` has no top/left `"1"` → `islands = 2`!
  - Row 1 connects both columns into **1** single island, yet the naive scan has no mechanism to merge the two earlier counts and falsely returns `2`.
  - *(Note: Union-Find fixes this by explicitly decrementing `islands` when merging top and left components, while DFS/BFS flood-fills the whole U-shape from `(0, 0)` immediately.)*

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Every time the outer grid scan lands on an unvisited `"1"`, it is guaranteed to be the first cell ever seen in a completely new island — because every previously discovered island was already flood-filled to completion.
- **State / Invariant:**
  - `seen[r][c]` (or sinking `grid[r][c]` to `"0"` in-place): `True` if and only if land cell `(r, c)` has already been assigned to a counted island and pushed onto the traversal stack/queue.
  - `islands`: equals the exact number of connected land components discovered so far.
- **Transition / Progression:**
  - Outer double loop scans `(row, col)` in row-major order.
  - On an unseen `"1"`, increment `islands`, mark `(row, col)` visited immediately, and push it to `stack` (or `queue`).
  - Inner flood-fill repeatedly pops `(r, c)`, checks its 4 orthogonal neighbors, and for every in-bounds unseen `"1"`, marks it visited *before* pushing it. When the stack/queue empties, the entire component is fully marked.

---

## 6. Visual Dry Run
Example 2 (`4 x 5` grid, expected output `3`):

```text
Grid:
  0 1 2 3 4
0 1 1 0 0 0
1 1 1 0 0 0
2 0 0 1 0 0
3 0 0 0 1 1

Scan (0,0)='1', unseen -> islands = 1, mark (0,0), stack = [(0,0)]
  pop (0,0) -> mark & push (1,0), (0,1)          stack = [(1,0), (0,1)]
  pop (0,1) -> mark & push (1,1)                 stack = [(1,0), (1,1)]
  pop (1,1) -> orthogonal neighbors all '0'/seen stack = [(1,0)]
  pop (1,0) -> orthogonal neighbors all '0'/seen stack = []
  --> Island #1 complete: {(0,0), (0,1), (1,0), (1,1)}

Scan (0,1)..(2,1) -> all '0' or already seen -> skip.

Scan (2,2)='1', unseen -> islands = 2, mark (2,2), stack = [(2,2)]
  pop (2,2) -> 4 orthogonal neighbors (1,2),(3,2),(2,1),(2,3) are all '0'
               (diagonal (1,1) and (3,3) do NOT connect!)
  --> Island #2 complete: {(2,2)}

Scan (2,3)..(3,2) -> all '0' -> skip.

Scan (3,3)='1', unseen -> islands = 3, mark (3,3), stack = [(3,3)]
  pop (3,3) -> mark & push (3,4)                 stack = [(3,4)]
  pop (3,4) -> (3,3) already seen                stack = []
  --> Island #3 complete: {(3,3), (3,4)}

Scan (3,4) -> already seen. Loop ends -> return 3.
```

---

## 7. Implementation Blueprint
1. **Initialize:** Record `rows = len(grid)` and `cols = len(grid[0])`. Allocate `seen = [[False] * cols for _ in range(rows)]` (or skip `seen` if using in-place sinking) and set `islands = 0`.
2. **Outer scan:** Iterate `row` in `0..rows-1` and `col` in `0..cols-1`. If `grid[row][col] != "1"` or `seen[row][col]` is already `True`, continue.
3. **Flood-fill component:**
   - Increment `islands` by `1`.
   - Mark `seen[row][col] = True` (or set `grid[row][col] = "0"`) and initialize `stack = [(row, col)]` (or `deque([(row, col)])` for BFS).
   - While the stack/queue is non-empty, pop `(r, c)`. For each `(dr, dc)` in the 4 orthogonal directions, compute `(nr, nc) = (r + dr, c + dc)`. If `(nr, nc)` is within bounds, `grid[nr][nc] == "1"`, and not `seen[nr][nc]`, mark it seen immediately and push `(nr, nc)`.
4. **Finalize:** After scanning every cell in the grid, return `islands`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - All `"0"` grid → returns `0`.
  - All `"1"` grid (`300 x 300 = 90,000` cells) → returns `1`; recursive DFS hits Python's recursion limit (`RecursionError`), whereas iterative DFS/BFS handles it cleanly.
  - `1 x 1` grid (`[["1"]]` → `1`, `[["0"]]` → `0`) and single-row / single-column strips → bounds checks `0 <= nr < rows and 0 <= nc < cols` handle them automatically.
- **Implementation traps:**
  - **Comparing with integer `1` instead of string `"1"`:** `grid[r][c] == 1` is always `False` in Python and silently returns `0`.
  - **Row aliasing in `seen`:** Writing `seen = [[False] * cols] * rows` causes marking `(0, c)` to mark every row in column `c`. Always use a list comprehension.
  - **Marking visited on pop instead of on discovery:** On an all-`"1"` grid, delaying `seen[nr][nc] = True` until pop causes exponential duplicate pushes into the stack/queue and triggers TLE/MLE.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `695. Max Area of Island` | `run 695` | Identical 4-directional flood-fill, but counts cells popped per component and returns the maximum area instead of the number of components. |
| `130. Surrounded Regions` | `run 130` | Uses the same grid flood-fill mechanics, seeded only from border cells to distinguish safe components from enclosed ones. |
| `323. Number of Connected Components in an Undirected Graph` | Not in repo | Same connected-components problem (and same DFS/BFS/Union-Find toolkit), given as an explicit edge list instead of a 2D grid. |
| `934. Shortest Bridge` | Not in repo | Phase 1 flood-fills one island just like this problem; Phase 2 runs multi-source BFS outward to reach the second island. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does a simple row-major scan that checks only top and left neighbors fail on a U-shaped island?
2. What happens on a `300 x 300` all-land grid if you mark cells visited on *pop* instead of on *push*, or if you use naive recursive DFS in Python?
3. What is the space-complexity trade-off between Iterative DFS with a `seen` matrix (`O(m * n)`) and In-Place BFS (`O(min(m, n))`)?

</details>
