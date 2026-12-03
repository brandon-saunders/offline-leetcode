# Preface: 48. Rotate Image

> **Topic:** `math-and-geometry` · **Difficulty:** Medium · **Core Pattern:** In-Place Coordinate Decomposition (Transpose + Row Reversal)

---

## 1. Prerequisites & Core Concepts
### 2D Matrix Reflections & Linear Transformations
- **What it is:** Any 90-degree rotation of a square grid is a rigid geometric transformation that can be factored into two simpler **reflections** (involutions that are their own inverse and easy to perform in place).
- **How it works:**
  - **Transpose** reflects the matrix across its main diagonal (`row == col`), mapping `(r, c) → (c, r)`.
  - **Horizontal reflection (row reversal)** reflects across the vertical center line, mapping `(r, c) → (r, n - 1 - c)`.
  - Composing them in order — **transpose, then reverse each row** — yields:
    $$(r, c) \xrightarrow{\text{transpose}} (c, r) \xrightarrow{\text{reverse row}} (c, n - 1 - r)$$
    which is the exact destination of a 90° clockwise rotation!
- **Key operations & costs:**
  - Upper-triangle transpose swaps: $\frac{n(n-1)}{2}$ swaps → $O(n^2)$ time, $O(1)$ space.
  - In-place reversal of all $n$ rows: $n \cdot \lfloor n/2 \rfloor$ swaps → $O(n^2)$ time, $O(1)$ space.
- **Python toolkit:** This problem uses only Python built-ins (no stdlib imports required):
  - Tuple-unpacking swap `matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]`: swaps two entries in place without a manual temporary variable.
  - `row.reverse()`: reverses a Python list **in place** in $O(n)$ time and $O(1)$ auxiliary space. (Do **not** use `row[::-1]` unless assigning back via slice `row[:] = row[::-1]`, because `row[::-1]` allocates a new list and `row = row[::-1]` only rebinds the loop variable!)

---

## 2. Problem Reframing
- **In plain English:** Given an $n \times n$ grid of integers, rotate it 90 degrees clockwise directly inside the existing 2D list without allocating another 2D grid.
- **Input → Output:** An $n \times n$ matrix `matrix` → returns `None`; `matrix` itself is mutated in place so that original cell `(r, c)` ends up at `(c, n - 1 - r)`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Rotate the square integer matrix 90 degrees clockwise." | Pure coordinate remapping: `(r, c) → (c, n - 1 - r)`. Check whether it factors into simple symmetries (transpose + reflect). |
| "Modify the provided matrix in place; do not allocate a second two-dimensional matrix." | Auxiliary space must be $O(1)$; copying into a fresh `n × n` grid violates the core constraint. |
| `n == len(matrix) == len(matrix[i])`, `1 <= n <= 20` | Guaranteed square matrix (so transpose stays in bounds on the same array). Every cell must move, making $O(n^2)$ time the theoretical lower bound. |

**What this rules out:**
- **Out-of-place coordinate copy (`rotated[c][n - 1 - r] = matrix[r][c]`):** Uses $O(n^2)$ extra memory, directly forbidden by the prompt.
- **One-by-one cell writes in place:** Overwriting `matrix[c][n - 1 - r]` before reading its original value destroys data unless you either run careful 4-way ring cycles or factor the rotation into self-contained 2-way swaps (transpose + row reverse).

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Two classic traps appear immediately:
  1. Allocate a helper matrix `rotated`, copy `rotated[c][n - 1 - r] = matrix[r][c]`, and copy back — works functionally, but violates the $O(1)$ in-place constraint.
  2. When writing the transpose in place, loop `for r in range(n): for c in range(n):` and swap `(r, c)` with `(c, r)`.
- **Counterexample / Bottleneck:** On `matrix = [[1, 2], [3, 4]]`, looping over *all* `(r, c)` swaps `(0, 1)` with `(1, 0)` (giving `[[1, 3], [2, 4]]`) and then later visits `(1, 0)` and swaps it right back with `(0, 1)`, leaving `[[1, 2], [3, 4]]` completely unchanged! You must restrict the inner loop to the strict upper triangle (`col` from `row + 1` to `n - 1`) so every off-diagonal pair is swapped exactly once.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Directly tracking 4-way cyclic swaps across concentric rings works, but getting all four index formulas right under pressure is error-prone. Splitting a 90° clockwise rotation into **transpose (swap across main diagonal) + reverse every row** reduces the problem to two trivial 2-element swaps with zero complicated index arithmetic.
  *(Handy symmetry check: transpose + reverse rows = 90° clockwise; transpose + reverse columns / top-to-bottom = 90° counter-clockwise.)*
- **State / Invariant:**
  - **After Phase 1 (Transpose):** Every element originally at `(r, c)` now sits at `(c, r)`. All diagonal elements `(r, r)` never move.
  - **After Phase 2 (Row Reversal):** Every element at `(c, r)` moves to `(c, n - 1 - r)`, which equals the exact 90° clockwise position of the original `(r, c)`.
- **Transition / Progression:**
  - Phase 1 must complete **before** Phase 2 starts (or at least every cell in a row must be transposed before that row is reversed). Doing the two phases as two separate clean passes guarantees no cell is touched out of order.

---

## 6. Visual Dry Run
Trace on Example 1: `matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]` ($n = 3$).

```text
Initial matrix:
  [1, 2, 3]
  [4, 5, 6]
  [7, 8, 9]

Phase 1: Transpose upper triangle (col > row)
  swap (0, 1) <-> (1, 0):  2 <-> 4   =>   [1, 4, 3]
                                          [2, 5, 6]
                                          [7, 8, 9]

  swap (0, 2) <-> (2, 0):  3 <-> 7   =>   [1, 4, 7]
                                          [2, 5, 6]
                                          [3, 8, 9]

  swap (1, 2) <-> (2, 1):  6 <-> 8   =>   [1, 4, 7]
                                          [2, 5, 8]
                                          [3, 6, 9]

Phase 2: Reverse each row in place
  row 0: [1, 4, 7] -> [7, 4, 1]
  row 1: [2, 5, 8] -> [8, 5, 2]
  row 2: [3, 6, 9] -> [9, 6, 3]

Final rotated matrix:
  [7, 4, 1]
  [8, 5, 2]
  [9, 6, 3]
```

Verify key cells: original `(0, 0) = 1` landed at `(0, 2)`; original `(0, 1) = 2` landed at `(1, 2)`; original `(2, 0) = 7` landed at `(0, 0)`.

---

## 7. Implementation Blueprint
1. **Initialize:** Store `size = len(matrix)`.
2. **Transpose in place:** Loop `row` from `0` to `size - 1`, and loop `col` from `row + 1` to `size - 1`. Swap `matrix[row][col]` with `matrix[col][row]`.
3. **Reverse every row:** Loop through each `row` in `matrix` and call `row.reverse()` to reverse its elements in place.
4. **Finalize:** Return nothing (`None`); `matrix` now holds the 90° clockwise rotated image.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `1 × 1` matrix (`[[5]]`): `range(row + 1, size)` is empty and reversing a 1-element list is a no-op; matrix stays `[[5]]`.
  - Even vs. odd `n` (e.g., `2 × 2`, `3 × 3`, `4 × 4`): Unlike 4-way ring rotation (where you must be careful about the center cell for odd `n`), transpose + row reverse handles even and odd dimensions identically without special cases.
  - Negative values and zeros (`-1000 <= matrix[i][j] <= 1000`): Never use value-based sentinels; swaps are completely value-agnostic.
- **Implementation traps:**
  - **Swapping the full grid (`for col in range(size)`):** Swaps every pair twice and undoes the transpose. Always start `col` at `row + 1`.
  - **Rebinding the loop variable (`for row in matrix: row = row[::-1]`):** Does **not** mutate `matrix`! Use `row.reverse()` (or a manual two-pointer swap inside `row`).
  - **Wrong order of operations:** Reversing rows *before* transposing rotates 90° **counter-clockwise**, not clockwise (`(r, c) → (r, n - 1 - c) → (n - 1 - c, r)`). Always verify on `(0, 0)` if unsure!

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `189. Rotate Array` | Not in repo | The 1D analog: decomposes an in-place rotation into simple reversals (three list reversals instead of transpose + row reversal). |
| `54. Spiral Matrix` | `run 54` | Processes a 2D matrix layer by layer from the outer boundary inward — the same geometric view used in the 4-way ring alternative to `Rotate Image`. |
| `73. Set Matrix Zeroes` | `run 73` | Another strict $O(1)$ auxiliary-space in-place matrix mutation problem where careful phase ordering prevents overwriting unread data. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Starting from cell `(r, c)`, trace its coordinates through transpose and then row reversal to prove you arrive at `(c, n - 1 - r)`.
2. Why must the inner transpose loop start at `col = row + 1` instead of `col = 0`?
3. What rotation do you get if you reverse every row *first* and transpose *second*, and how would you fix it without changing the order?

</details>
