# Preface: 36. Valid Sudoku

> **Topic:** `arrays-and-hashing` · **Difficulty:** Medium · **Core Pattern:** Hash Sets per Row, Column, and 3×3 Box (or 9-Bit Bitmasks)

---

## 1. Prerequisites & Core Concepts
### Hash Set & 2D Coordinate Partitioning
- **What it is:** A hash set stores unique items with `O(1)` average membership testing. Here, we keep 27 independent sets — 9 for rows, 9 for columns, and 9 for the aligned 3×3 sub-boxes — so every filled cell is validated against all three Sudoku constraints simultaneously.
- **How it works:** As you visit cell `(r, c)`, integer division partitions the 9×9 grid into a 3×3 grid of boxes: `r // 3` gives the box row (`0..2`) and `c // 3` gives the box column (`0..2`). Flattening that 2D box coordinate gives a unique index `box = 3 * (r // 3) + c // 3` in `0..8`.
- **Key operations & costs:**
  - Membership check (`digit in unit_set`): `O(1)` average
  - Insertion (`unit_set.add(digit)`): `O(1)` average
  - Single-pass validation over fixed 9×9 board: `O(1)` time and `O(1)` space (`O(n^2)` time and `O(n^2)` space for a generalized `n × n` board)
- **Python toolkit:** This problem uses Python built-ins only — no standard-library imports are needed.
  - `[set() for _ in range(9)]`: creates 9 *distinct* empty sets (never write `[set()] * 9`, which makes 9 aliases to the same set!).
  - Tuple keys also work (`boxes[(r // 3, c // 3)]`), though indexing a 9-element list via `3 * (r // 3) + c // 3` avoids extra tuple hashing.

### Integer Bitmasking (Space/Constant-Factor Optimization)
- **What it is:** Because Sudoku digits are strictly `"1"` through `"9"`, each set of seen digits fits inside a single 9-bit integer instead of a Python `set`.
- **How it works:** Digit `d` maps to bit `1 << (int(d) - 1)`. Testing membership is `mask & bit`, and recording the digit is `mask |= bit`.
- **Key operations & costs:** Bitwise AND/OR run in `O(1)` with tiny constant overhead and only 27 integers total (`[0] * 9` for rows, columns, and boxes).

---

## 2. Problem Reframing
- **In plain English:** Given a partially filled 9×9 grid of `"1"`–`"9"` and `"."`, verify that no digit appears more than once in any row, any column, or any of the nine 3×3 sub-boxes. Ignore `"."` cells, and do **not** check whether the board can eventually be solved.
- **Input → Output:** `board: list[list[str]]` (9×9) → `True` if all currently filled cells obey the three uniqueness rules, `False` as soon as any duplicate is detected.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "No digit repeats in a row / column / 3-by-3 box" | Pure duplicate-detection across three overlapping groupings — ideal for hash sets (or 9-bit masks). |
| `len(board) == 9`, every row has length 9, cells are `"."` or `"1"`–`"9"` | Fixed small alphabet (9 values) and fixed grid (81 cells) mean both `O(1)` time and `O(1)` space, and bitmasks fit easily in a single integer. |
| "A valid partial board need not have a possible completion; do not solve the puzzle" | Rules out search/backtracking completely — only local consistency of existing digits matters. |

**What this rules out:**
- **Backtracking / DFS (`Sudoku Solver`):** Attempting to complete the board is both unnecessary and *incorrect* — a partial board with no valid completion can still be valid under this problem's rules.
- **Sorting rows/columns:** Mutates the board or allocates extra copies, and still needs a separate box-extraction pass.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Two common traps arise here:
  1. Trying to solve the board with backtracking to verify it's a "valid Sudoku puzzle."
  2. Computing the 3×3 box index carelessly — e.g., using `r // 3 + c // 3` instead of `3 * (r // 3) + c // 3`.
- **Counterexample / Bottleneck:**
  - **Solvability trap:** A board where row 0 has `1..8` and cell `(0, 8)` is empty, while column 8 already contains `9` at `(5, 8)`, has **no** legal digit for `(0, 8)` (unsolvable), yet has zero duplicate digits in any row, column, or box — the required output is `True`, whereas a solver returns `False`.
  - **Broken box formula (`r // 3 + c // 3`):** Cell `(0, 3)` sits in the top-middle box (box `1`) and cell `(3, 0)` sits in the middle-left box (box `3`). Both produce `0 + 1 = 1` and `1 + 0 = 1`. If both cells hold `"8"`, the wrong formula falsely flags a box collision and returns `False` on a valid board.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Every cell `(r, c)` belongs to exactly three constraint groups: row `r`, column `c`, and sub-box `3 * (r // 3) + c // 3`. Tracking seen digits for all 27 groups in parallel lets a single pass over the 81 cells validate all three rules at once, failing fast on the first conflict.
- **State / Invariant:** After processing all cells before `(r, c)` in row-major order:
  - `rows[i]` holds every non-empty digit seen so far in row `i` (all distinct).
  - `columns[j]` holds every non-empty digit seen so far in column `j` (all distinct).
  - `boxes[b]` holds every non-empty digit seen so far in 3×3 box `b` (all distinct).
- **Transition / Progression:** For each cell `(r, c)`, if `board[r][c] == "."`, skip it. Otherwise compute `box = 3 * (r // 3) + c // 3`. If `digit` is already in `rows[r]`, `columns[c]`, or `boxes[box]`, return `False`; else insert `digit` into all three sets and continue.

---

## 6. Visual Dry Run
Box index layout (`box = 3 * (r // 3) + c // 3`):
```text
c:   0 1 2 | 3 4 5 | 6 7 8
r 0-2:  0  |   1   |   2
r 3-5:  3  |   4   |   5
r 6-8:  6  |   7   |   8
```

Tracing **Example 2** (Example 1 with `board[0][0]` changed to `"8"`):
```text
Cell   | Digit | Box | Check (rows[r], cols[c], boxes[box])   | Action
-------+-------+-----+----------------------------------------+-------------------------------
(0, 0) |  "8"  |  0  | all clear                              | add "8" to r0, c0, b0
(0, 1) |  "3"  |  0  | all clear                              | add "3" to r0, c1, b0
(0, 4) |  "7"  |  1  | all clear                              | add "7" to r0, c4, b1
(1, 0) |  "6"  |  0  | all clear                              | add "6" to r1, c0, b0
(1, 3) |  "1"  |  1  | all clear                              | add "1" to r1, c3, b1
(1, 4) |  "9"  |  1  | all clear                              | add "9" to r1, c4, b1
(1, 5) |  "5"  |  1  | all clear                              | add "5" to r1, c5, b1
(2, 1) |  "9"  |  0  | all clear (r2={}, c1={"3"}, b0={8,3,6})| add "9" to r2, c1, b0
(2, 2) |  "8"  |  0  | "8" in boxes[0] = {"8","3","6","9"}!   | CONFLICT -> return False!
```

---

## 7. Implementation Blueprint
1. **Initialize:** Allocate three lists of 9 empty sets: `rows`, `columns`, and `boxes` (or three lists of 9 zero integers for the bitmask version).
2. **Main loop:** Iterate `r` from `0` to `8` and `c` from `0` to `8`. Read `digit = board[r][c]`; if `digit == "."`, `continue`.
3. **Update / Transition:**
   - Compute `box = 3 * (r // 3) + c // 3`.
   - Check whether `digit` already exists in `rows[r]`, `columns[c]`, or `boxes[box]` (for bitmasks, compute `bit = 1 << (int(digit) - 1)` and test bitwise AND against each mask).
   - If any check hits, immediately return `False`.
   - Otherwise, add `digit` to `rows[r]`, `columns[c]`, and `boxes[box]` (or OR `bit` into all three masks).
4. **Finalize:** If all 81 cells pass without conflict, return `True`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Completely empty board (all `"."`): every cell is skipped; must return `True`.
  - Completely filled valid board: all 81 cells are checked; every set reaches size 9 and returns `True`.
  - Conflict at the very last cell `(8, 8)`: ensures loop bounds cover indices `0..8` inclusive.
- **Implementation traps:**
  - **Shallow-copy aliasing bug:** Writing `rows = [set()] * 9` creates 9 references to the *exact same* set object, causing every digit on the board to collide immediately. Always use `[set() for _ in range(9)]`. (By contrast, `[0] * 9` is safe for integers because ints are immutable.)
  - **Forgetting to skip `"."`:** Treating `"."` as a digit triggers an immediate false duplicate on the second empty cell in any row.
  - **String vs. int conversion in bitmasking:** Board entries are strings (`"1"`..`"9"`), not ints; remember `int(digit) - 1` (or `ord(digit) - ord("1")`) when computing bit shifts.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `37. Sudoku Solver` | Not in repo | Uses the exact same row, column, and 3×3 box tracking, adding backtracking to actually fill `"."` cells. |
| `217. Contains Duplicate` | `run 217` | Distills the core `O(1)` hash-set duplicate check to a single 1D array. |
| `73. Set Matrix Zeroes` | `run 73` | Another 2D matrix problem that tracks independent per-row and per-column state during a grid scan. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. What is the formula mapping grid coordinates `(r, c)` to a unique 3×3 box index `0..8`, and why does `r // 3 + c // 3` fail?
2. Why does `[set()] * 9` break in Python, whereas `[0] * 9` works fine for the bitmask solution?
3. If a partial board has no conflicts among its filled cells, yet no valid full Sudoku completion exists, should the function return `True` or `False`?

</details>
