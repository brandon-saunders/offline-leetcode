# Preface: 62. Unique Paths

> **Topic:** `2d-dp` · **Difficulty:** Medium · **Core Pattern:** Grid Counting DP (1D Rolling-Row Optimization)

---

## 1. Prerequisites & Core Concepts
### Grid Dynamic Programming on a DAG (1D Space Optimization)
- **What it is:** A bottom-up counting DP over an `m × n` grid where movement is restricted to right and down. Because moves never revisit a previous row or column, the grid forms a directed acyclic graph (DAG), and every cell's path count is the sum of its incoming neighbors (above and left).
- **How it works:** In a full 2D table, row `r` depends only on row `r - 1` and the already-computed cell to the left in row `r`. Maintaining a single 1D array `ways` of length `n` and updating it left-to-right computes `ways[col] = ways[col] (above) + ways[col - 1] (left)` in place.
- **Key operations & costs:**
  - Time: `O(m · n)` — one `O(1)` addition per interior cell.
  - Space: `O(n)` — a single row of `n` integers (or `O(min(m, n))` if you iterate over the longer dimension as rows).
- **Python toolkit:** The 1D DP uses only Python built-ins (`list`, `range`). For the optional `O(min(m, n))` combinatorics closed form (covered in `solution.md`'s Bonus):
```python
import math
```
  - `[1] * n` initializes row 0 in `O(n)` since every top-border cell has exactly 1 path.
  - `math.comb(m + n - 2, min(m, n) - 1)` computes the binomial coefficient exact-integer result in `O(min(m, n))` time and `O(1)` space without overflow (Python ints have arbitrary precision).

---

## 2. Problem Reframing
- **In plain English:** Count the total number of distinct routes from the top-left corner `(0, 0)` to the bottom-right corner `(m - 1, n - 1)` of an `m × n` grid when every step goes either one cell right or one cell down.
- **Input → Output:** Given two positive integers `m` (rows) and `n` (columns), return the integer count of unique paths (guaranteed `<= 2 * 10**9`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "how many different paths" + "move one cell right or one cell down" | Counting paths on a monotone grid DAG — textbook additive 2D DP |
| `1 <= m, n <= 100` | `m · n <= 10,000` makes `O(m · n)` DP instantaneous, whereas exponential `O(2^(m + n))` DFS fails catastrophically |
| Uniform open grid with no obstacles or weights | All first-row and first-column cells have base value `1`; every interior cell is simply `above + left` (Pascal's triangle rotated 45°) |

**What this rules out:**
- **BFS / Dijkstra:** Those find *shortest* paths; here every valid path has the exact same length `m + n - 2`, and we want the *count* of paths.
- **Backtracking / DFS enumeration:** Explicitly walking every path takes time proportional to the output (up to `2 × 10^9` paths!), causing TLE.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Write recursive DFS `dfs(r, c) = dfs(r + 1, c) + dfs(r, c + 1)` from `(0, 0)` to `(m - 1, n - 1)` without memoization.
- **Counterexample / Bottleneck:** On a modest `20 × 20` grid, the number of paths is `C(38, 19) = 35,345,263,800` (~35 billion), and DFS visits each path individually because interior cells like `(10, 10)` are reached along millions of different prefixes and recomputed from scratch every time. Even at `m = 100, n = 100`, naive DFS is `O(2^(m + n))`, while DP solves it in fewer than `10,000` additions.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Any path arriving at cell `(r, c)` must have stepped in from either `(r - 1, c)` (moving down) or `(r, c - 1)` (moving right), and those two sets of paths are completely disjoint. Therefore:
  $$\text{ways}(r, c) = \text{ways}(r - 1, c) + \text{ways}(r, c - 1)$$
- **State / Invariant:** After completing outer iteration `r`, `ways[col]` equals the exact number of unique paths from `(0, 0)` to `(r, col)`. Column `0` stays `1` on every row because the only way to reach `(r, 0)` is going straight down.
- **Transition / Progression:**
  - Start with `ways = [1] * n` (row `0`: going straight right gives 1 path to every column).
  - For each subsequent row `1 .. m - 1`, iterate `col` strictly **left to right** from `1` to `n - 1`:
    - Before the update, `ways[col]` still holds row `r - 1`'s count (from above).
    - `ways[col - 1]` has *already* been updated for row `r` (from the left).
    - Adding `ways[col] += ways[col - 1]` combines both in place.
  - *(Combinatorial view: every path makes exactly `m - 1` down moves and `n - 1` right moves in some order, so the count is also $\binom{m + n - 2}{m - 1}$.)*

---

## 6. Visual Dry Run
Tracing 1D `ways` on Example 1 (`m = 3, n = 7`):

```text
col:          0    1    2    3    4    5    6
──────────────────────────────────────────────
row 0 (init)  1    1    1    1    1    1    1    <- all top-border cells have 1 path

row 1:        1   +1   +2   +3   +4   +5   +6    <- ways[col] += ways[col - 1]
              1    2    3    4    5    6    7

row 2:        1   +1   +3   +6  +10  +15  +21
              1    3    6   10   15   21   28    <- key: ways[6] = 7 (above) + 21 (left) = 28
──────────────────────────────────────────────
Return ways[-1] = 28   (matches math.comb(3 + 7 - 2, 2) = C(8, 2) = 28)
```

---

## 7. Implementation Blueprint
1. **Initialize:** Create a 1D list `ways` of length `n` filled with `1`s (representing row `0`).
2. **Outer loop:** Iterate `m - 1` times for rows `1` through `m - 1` (skipped automatically if `m == 1`).
3. **Inner loop & update:** Iterate `col` from `1` to `n - 1` (left to right) and add `ways[col - 1]` into `ways[col]`. Leave `ways[0]` untouched as `1`.
4. **Finalize:** Return `ways[-1]`, the path count at `(m - 1, n - 1)`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `m = 1, n = 1` → `1` (already at the destination; 0 moves count as 1 valid path; both loops skip and `ways[-1] = 1`).
  - Single row (`m = 1, n = 100`) or single column (`m = 100, n = 1`) → `1` (only one straight path).
  - Asymmetric dimensions (e.g., `m = 100, n = 2` vs `m = 2, n = 100`) → result is symmetric (`100`).
- **Implementation traps:**
  - **Iterating `col` right-to-left in the 1D optimization:** Reversing the inner loop reads `ways[col - 1]` from the *previous* row (upper-left diagonal) instead of the current row's left neighbor, giving wrong counts.
  - **Starting `col` at `0`:** Accessing `ways[col - 1]` when `col == 0` in Python wraps around to `ways[-1]` instead of raising an `IndexError`, silently corrupting the entire table! Always start the inner loop at `col = 1`.
  - **Off-by-one in the combinatorics formula:** A `3 × 7` grid needs `(3 - 1) + (7 - 1) = 8` steps, *not* `3 + 7 = 10`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `64. Minimum Path Sum` | Not in repo | Identical right/down grid DAG and 1D rolling-row pattern, but minimizes weighted sum (`min` + cell value) instead of counting paths. |
| `70. Climbing Stairs` | `run 70` | 1D counterpart: counts paths in a linear DAG by summing the two predecessor states. |
| `931. Minimum Falling Path Sum` | Not in repo | Row-by-row grid DP, but each cell has 3 predecessors above (requires care with left/right overwriting in 1D). |
| `174. Dungeon Game` | Not in repo | Same right/down grid movement, but positive-health constraints force filling DP backward from bottom-right to top-left. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. In the 1D array `ways`, what do `ways[col]` (before update) and `ways[col - 1]` (already updated) represent geometrically on the 2D grid?
2. What subtle Python bug happens if your inner loop starts at `col = 0` instead of `col = 1`?
3. How does the grid path count reduce to a single binomial coefficient, and what are its two parameters?

</details>
