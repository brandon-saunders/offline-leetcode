# Preface: 130. Surrounded Regions

> **Topic:** `graphs` · **Difficulty:** Medium · **Core Pattern:** Reverse Grid Flood-Fill (Boundary DFS)

---

## 1. Prerequisites & Core Concepts

### Grid Flood-Fill (Iterative DFS / BFS)
- **What it is:** Treating a 2D matrix as an undirected graph where each cell `(r, c)` is connected to up to 4 orthogonal neighbors (up, down, left, right), and exploring an entire connected component of matching cells.
- **How it works:** Starting from seed cells, push discovered cells onto an explicit stack (DFS) or queue (BFS) and immediately mark them visited so each cell is processed at most once. Using an explicit stack avoids Python's recursion depth limit (~1000) on large grids (`200 x 200 = 40,000` cells).
- **Key operations & costs:**
  - Check bounds and cell value for 4 orthogonal neighbors: $O(1)$ per cell
  - Push / pop coordinates on a Python `list` stack: $O(1)$ amortized
  - Full-board traversal + final sweep: $O(m \cdot n)$ total time
- **Python toolkit:**
  - Uses only Python built-ins — no standard-library imports required.
  - A plain `list` serves as an iterative DFS stack (`stack.append((r, c))` and `stack.pop()`).
  - A constant 4-direction tuple `((1, 0), (-1, 0), (0, 1), (0, -1))` keeps neighbor iteration concise and bug-free.
  - In-place temporary sentinel marking (`board[r][c] = "#"`) doubles as the visited structure, eliminating a separate $m \times n$ `visited` matrix.

---

## 2. Problem Reframing
- **In plain English:** Flip every `"O"` cell on the board to `"X"` **unless** it belongs to a 4-directionally connected region of `"O"` cells that touches any of the four outer edges of the grid.
- **Input → Output:** Given an `m x n` character grid `board` containing `"X"` and `"O"`, mutate `board` **in place** so every surrounded `"O"` becomes `"X"` and every border-connected `"O"` remains `"O"`. Return `None`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "connected through horizontal or vertical neighbors" | 4-directional implicit grid graph — connected components via DFS or BFS |
| "surrounded exactly when none of its cells touches a board edge" | Complementary property: it is far easier to find the **escaping** (border-connected) `"O"`s than to test whether each interior `"O"` is trapped |
| `1 <= m, n <= 200` (up to `40,000` cells) | Requires linear $O(m \cdot n)$ time, and an all-`"O"` snake can be `40,000` cells deep — prefer iterative DFS (or BFS) over recursive DFS to avoid `RecursionError` |
| "Modify `board` **in place**" | You can reuse `board` itself with a temporary sentinel (`"#"`) to distinguish safe `"O"`s from unvisited `"O"`s |

**What this rules out:**
- **Single-pass local neighbor check:** Whether an `"O"` is surrounded depends on global connectivity to the border, not just its 4 immediate neighbors.
- **Per-cell reachability search:** Running a fresh DFS/BFS from every `"O"` cell to check if it reaches a border repeats work across components and degrades to $O((m \cdot n)^2)$.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (local check):** Flip any interior `"O"` whose 4 neighbors are `"X"`.
  - **Counterexample:** In `[["X","X","X","X"],["X","O","O","X"],["X","X","X","X"]]`, `(1, 1)` has `"O"` to its right, so a local check leaves it untouched even though the entire two-cell region is completely surrounded and must be captured.
- **Second instinct (inward-out search from every `"O"`):** For each `"O"` cell, launch a DFS to test whether it can reach the border; if not, mark it for capture.
  - **Bottleneck:** On a `200 x 200` board with an `"X"` frame and `198 x 198 ≈ 39,204` interior `"O"` cells, checking each cell independently walks the entire interior component each time: $\sim (3.9 \times 10^4)^2 \approx 1.5 \times 10^9$ steps ($O((m \cdot n)^2)$ time).

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Flip the question upside down. Instead of asking *"Which `"O"` cells are trapped?"*, ask *"Which `"O"` cells are **safe**?"* Every safe `"O"` must be connected to at least one `"O"` sitting on the board's perimeter. So seed one multi-source flood-fill from all border `"O"` cells — everything it reaches is safe, and every `"O"` it never touches is guaranteed to be surrounded.
- **State / Invariant:** At every moment during the flood-fill, the board uses a 3-state encoding:
  - `"X"`: wall / impassable cell.
  - `"#"`: `"O"` cell already proven to be connected to the border (and already pushed onto `stack`).
  - `"O"`: `"O"` cell not yet reached from the border.
- **Transition / Progression:**
  1. Scan the four borders (`col 0`, `col cols-1`, `row 0`, `row rows-1`), converting border `"O"`s to `"#"` and pushing them onto `stack`.
  2. Pop cells from `stack`, converting any adjacent `"O"` to `"#"` and pushing it. Because cells change from `"O"` to `"#"` *at push time*, each cell enters `stack` at most once.
  3. After `stack` empties, every remaining `"O"` is provably surrounded (flip to `"X"`), and every `"#"` is provably safe (restore to `"O"`).

---

## 6. Visual Dry Run
Example 1: `rows = 4, cols = 4`

```text
Initial board:        Phase 1 (seed borders):     Phase 2 (flood-fill):
  0 1 2 3               0 1 2 3                     Pop (3, 1):
0 X X X X             0 X X X X                     - (2,1)='X', (3,0)='X', (3,2)='X'
1 X O O X             1 X O O X                     - (4,1) out of bounds
2 X X O X             2 X X O X                     Note: (2,2) is DIAGONAL to (3,1),
3 X O X X             3 X # X X  <-- stack=[(3,1)]  so it is NOT reached!

Phase 3 (full-board sweep: 'O' -> 'X', '#' -> 'O'):
  (1,1) 'O' -> 'X'    (1,2) 'O' -> 'X'    (2,2) 'O' -> 'X'    (3,1) '#' -> 'O'

Final board:
  0 1 2 3
0 X X X X
1 X X X X
2 X X X X
3 X O X X
```

---

## 7. Implementation Blueprint
1. **Initialize:** Read `rows = len(board)` and `cols = len(board[0])`. Create an empty `stack` and a helper `mark(r, c)` that, if `board[r][c] == "O"`, overwrites it with `"#"` and appends `(r, c)` to `stack`.
2. **Seed the four borders:**
   - Loop `r` from `0` to `rows - 1`: call `mark(r, 0)` and `mark(r, cols - 1)`.
   - Loop `c` from `0` to `cols - 1`: call `mark(0, c)` and `mark(rows - 1, c)`.
   *(Corners are checked twice, which is harmless because `mark` only triggers on `"O"`.)*
3. **Flood-fill inward:** While `stack` is non-empty, pop `(r, c)` and check all 4 orthogonal neighbors `(nr, nc)`. Whenever `(nr, nc)` is in bounds, call `mark(nr, nc)`.
4. **Finalize (single sweep):** Loop over every `(r, c)` in the board:
   - If `board[r][c] == "O"`, set it to `"X"` (captured).
   - Else if `board[r][c] == "#"`, set it back to `"O"` (restored).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `1 x 1` board (`[["X"]]` or `[["O"]]`) or thin `1 x n` / `m x 1` strips → every cell sits on a border, so zero `"O"`s should ever be captured. Checking all four edges handles `rows == 1` or `cols == 1` cleanly without special-casing.
  - All `"X"` board → border scan pushes nothing, flood-fill is skipped, board unchanged.
  - All `"O"` board → entire board turns `"#"` then restores to `"O"`; iterative stack prevents Python `RecursionError` (`40,000` cells > default recursion limit `1000`).
- **Implementation traps:**
  - **Swapping the two final-sweep branches carelessly:** Using two sequential `if` statements (`if == "O": ...` followed by `if == "#": ...`) is fine here only if `"#"` converts to `"O"` *after* `"O"` converts to `"X"` — using `if / elif` makes the order impossible to get wrong.
  - **Marking on pop instead of push:** If you push `(nr, nc)` without setting `board[nr][nc] = "#"` first, multiple neighbors can push the same cell onto `stack`, inflating memory and runtime.
  - **Mutating `"#"` with a valid board character:** Never use `"X"` as your temporary marker; you would lose track of which cells were original `"X"`s versus safe `"O"`s.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `417. Pacific Atlantic Water Flow` | `run 417` | Exact same "reverse from the border" insight: flood-fill inward from the ocean edges instead of testing reachability from every interior cell. |
| `200. Number of Islands` | `run 200` | Same 4-directional grid flood-fill mechanics, but counts all components anywhere on the grid rather than separating border-connected from enclosed regions. |
| `286. Walls and Gates` | Not in repo | Also flips the traversal direction by seeding a multi-source search from boundary/target cells rather than running separate searches from every empty room. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why do we start DFS/BFS from the four borders instead of from interior `"O"` cells?
2. What do the three characters `"X"`, `"O"`, and `"#"` represent right after the flood-fill finishes and before the final sweep?
3. Why is an iterative stack (or BFS queue) safer than recursive DFS on a `200 x 200` grid in Python?

</details>
