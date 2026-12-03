# Preface: 695. Max Area of Island

> **Topic:** `graphs` · **Difficulty:** Medium · **Core Pattern:** Grid Flood Fill (Connected Component Size via DFS)

---

## 1. Prerequisites & Core Concepts

### Grid Flood Fill (Connected Components via DFS)
- **What it is:** A graph traversal technique on a 2D matrix where every `1` cell is a vertex and orthogonal adjacency (up, down, left, right) defines undirected edges. Each maximal group of connected `1`s is a connected component ("island").
- **How it works:** Scan the grid cell by cell. Whenever you encounter an unvisited `1`, launch a Depth-First Search (DFS) — either iteratively with an explicit stack or recursively — to visit every `1` reachable from that seed cell. Counting how many cells are explored in that single traversal yields that island's exact area.
- **Key operations & costs:**
  - Outer scan of all cells: $O(m \cdot n)$.
  - Each land cell is discovered, marked visited, and expanded at most once, checking 4 neighbors in $O(1)$ time.
  - Total time: $O(m \cdot n)$; total space: $O(m \cdot n)$ worst case (an all-land grid) for the visited set and DFS stack.
- **Python toolkit:**
  - This problem uses only Python built-ins — no standard-library imports are needed.
  - Use a `set` of `(r, c)` tuples (`seen = set()`) for $O(1)$ membership tests without mutating the caller's input `grid`.
  - Use a plain Python `list` as an explicit LIFO stack (`.append((nr, nc))` and `.pop()`) for iterative DFS; it avoids recursion limits on large grids while running in $O(1)$ amortized per push/pop.
  - Loop over `((1, 0), (-1, 0), (0, 1), (0, -1))` to visit strictly the 4 edge-sharing neighbors (never diagonals).

---

## 2. Problem Reframing
- **In plain English:** Given a 2D binary matrix of water (`0`) and land (`1`), find the largest connected component of `1`s where cells only connect horizontally or vertically (not diagonally). Return its cell count, or `0` if there is no land.
- **Input → Output:** An `m × n` binary matrix `grid` of `0`s and `1`s → an integer representing the maximum number of cells in any single 4-directionally connected island (`0` if all cells are `0`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "joined through shared edges, not just corners" | 4-directional implicit grid graph (`dr, dc` in `(±1, 0), (0, ±1)`), excluding diagonals. |
| "largest island area" (count cells per connected group) | Find the maximum size among all connected components → outer grid scan + flood fill (DFS or BFS). |
| `1 <= m, n <= 50` (at most `2,500` cells) | Both iterative DFS and recursive DFS easily fit in time ($O(m \cdot n) \le 2500$) and space, though iterative DFS avoids hitting Python's default recursion limit (~1000 frames) on an all-land `50 × 50` snake/grid. |
| No shortest-path or layer-order requirement | DFS (stack or recursion) is just as optimal as BFS and uses a lightweight list stack. |

**What this rules out:**
- **Row-by-row Dynamic Programming:** An island can snake upward, downward, left, and right (e.g., U-shaped or spiral islands), so a single directional DP pass cannot capture arbitrary 2D connectivity.
- **Multi-Source BFS:** We want each island's *individual* size separately, not merged waves from all land cells at once.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (flawed local DP / single scan):** Scan top-to-bottom, left-to-right, and try to accumulate `area[r][c] = 1 + area[r-1][c] + area[r][c-1]`.
- **Counterexample:** Consider this `2 × 3` U-shaped island:
  ```text
  1 0 1
  1 1 1
  ```
  - Scanning left-to-right on row 0 assigns `(0, 0) → 1` and `(0, 2) → 1` independently.
  - On row 1, `(1, 0) → 2`, `(1, 1) → 3`, `(1, 2) → 1 + 1 + 3 = 5` — that happened to match here, **until** you have a `2 × 2` square `[[1, 1], [1, 1]]`:
    - `(0, 0) → 1`, `(0, 1) → 2`, `(1, 0) → 2`, and `(1, 1) → 1 + 2 + 2 = 5` (double-counting `(0, 0)`! True area is `4`).
  - Even worse, an inverted-U shape merges two branches that only meet at the top, which a forward scan cannot reconcile without a full traversal or Union-Find.
- **Second trap (Python recursion limit):** On a `50 × 50` all-land grid (`2,500` cells), naive recursive DFS can reach recursion depth `2,500`, exceeding Python's default recursion limit of `1,000` (`RecursionError`)! Using iterative DFS with an explicit stack completely eliminates this risk.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Islands are completely disjoint connected components — no land cell can belong to two different islands. Therefore, once a flood fill starts at an unvisited `1`, every cell it discovers belongs to that same island and never needs to be visited again for the rest of the algorithm.
- **State / Invariant:**
  - `seen` contains every land cell already discovered (either fully counted or currently sitting in `pending`).
  - `pending` holds discovered-but-unexpanded cells belonging strictly to the **current** island.
  - `area` equals the exact number of cells popped and counted from the current island so far.
  - `largest` holds the maximum area among all completely explored islands seen so far.
- **Transition / Progression:** Mark a neighbor `(nr, nc)` in `seen` **immediately when pushing it** onto `pending` (not when popping it). This guarantees each cell enters `pending` once and increments `area` exactly once.

---

## 6. Visual Dry Run
Tracing the 5×4 lower-right region from Example 1 (rows `3..7`, cols `7..10` re-indexed to `0..4`, `0..3`), which contains both the 6-cell island and the diagonally adjacent 5-cell island:

```text
Subgrid:
r\c  0  1  2  3
 0   0  1  0  1
 1   0  1  1  1
 2   0  0  0  1
 3   1  1  1  0
 4   1  1  0  0

Outer scan hits first unvisited 1 at (0, 1):
  Start Island #1: seen={(0,1)}, pending=[(0,1)], area=0
  - pop (0,1) -> area=1; push (1,1)
  - pop (1,1) -> area=2; push (1,2)
  - pop (1,2) -> area=3; push (1,3)
  - pop (1,3) -> area=4; push (2,3), (0,3)
  - pop (0,3) -> area=5; no unvisited 4-neighbors
  - pop (2,3) -> area=6; (3,2) is DIAGONAL -> NOT visited!  <-- key decision
  pending empty -> largest = max(0, 6) = 6

Outer scan skips already-seen cells (0,3), (1,1..3), (2,3)...
Outer scan hits next unvisited 1 at (3, 0):
  Start Island #2: pending=[(3,0)], area=0
  - explores (3,0) -> (4,0), (3,1) -> (4,1), (3,2)  (each marked on push!)
  - all 5 cells popped -> area=5
  pending empty -> largest = max(6, 5) = 6

Remaining cells are 0 or already in seen.
Final answer: 6
```

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Record `rows = len(grid)` and `cols = len(grid[0])`.
   - Create an empty `seen` set and set `largest = 0`.
2. **Main loop (outer grid scan):**
   - Iterate `row` from `0` to `rows - 1` and `col` from `0` to `cols - 1`.
   - Skip if `grid[row][col] == 0` or `(row, col)` is already in `seen`.
3. **Update / Transition (iterative flood fill):**
   - Add `(row, col)` to `seen`, initialize `pending = [(row, col)]`, and set `area = 0`.
   - While `pending` is non-empty:
     - Pop `(r, c)` from `pending` and increment `area` by `1`.
     - For each of the 4 orthogonal offsets `(dr, dc)`, compute `(nr, nc) = (r + dr, c + dc)`.
     - If `(nr, nc)` is in bounds, `grid[nr][nc] == 1`, and `(nr, nc)` is not in `seen`, immediately add `(nr, nc)` to `seen` and push `(nr, nc)` onto `pending`.
   - After `pending` empties, update `largest = max(largest, area)`.
4. **Finalize:**
   - Return `largest` (naturally `0` if no `1` was ever encountered).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - All-water grid (like Example 2) → never enters flood fill; returns `0`.
  - All-land `50 × 50` grid → returns `2500`; tests stack depth (recursive DFS can crash with `RecursionError` unless `sys.setrecursionlimit` is raised or iterative DFS is used).
  - `1 × 1` grid (`[[0]]` → `0`, `[[1]]` → `1`).
- **Implementation traps:**
  - **Double-counting cells in iterative DFS:** If you only add `(r, c)` to `seen` *after popping* instead of *when pushing*, a `2 × 2` block of `1`s pushes the opposite corner twice onto the stack and inflates `area` from `4` to `5`.
  - **Counting diagonals:** Including `(±1, ±1)` merges diagonally touching islands (producing `11` instead of `6` on Example 1).
  - **Forgetting to reset `area = 0` per island:** Accumulates the total land across the entire grid instead of the maximum single island.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `200. Number of Islands` | `run 200` | Identical 4-directional grid flood fill, but counts how many islands exist instead of tracking the largest island's area. |
| `130. Surrounded Regions` | `run 130` | Uses the same grid DFS flood fill, starting only from border cells to identify components that are *not* surrounded. |
| `417. Pacific Atlantic Water Flow` | `run 417` | Runs grid DFS/BFS from two border sets with height-monotonicity edge rules rather than plain binary `0`/`1` connectivity. |
| `934. Shortest Bridge` | Not in repo | Uses this exact island flood fill as Phase 1 to collect one entire island, then switches to multi-source BFS to measure the gap to the second island. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. In iterative DFS, what concrete bug occurs on a `2 × 2` grid of all `1`s if you add cells to `seen` when popping them instead of when pushing them?
2. Why can recursive DFS fail on a `50 × 50` all-land grid in Python even though the time complexity is still $O(m \cdot n)$?
3. Why does a single top-left to bottom-right DP scan fail to compute island areas accurately?

</details>
