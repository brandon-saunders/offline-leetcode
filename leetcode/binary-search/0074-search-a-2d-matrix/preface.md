# Preface: 74. Search a 2D Matrix

> **Topic:** `binary-search` · **Difficulty:** Medium · **Core Pattern:** Binary Search on Virtual 1D Flattened Index

---

## 1. Prerequisites & Core Concepts
### Virtual 1D Coordinate Mapping + Binary Search
- **What it is:** Treating a row-major `m × n` 2D grid as a single contiguous 1D array of length `m * n` without allocating any extra memory, by translating any 1D index `k` in `[0, m * n - 1]` back to `(row, col)` on the fly.
- **How it works:** Because each row has exactly `n` columns, `k` steps past the start of the matrix advances `k // n` full rows and `k % n` columns into that row. Whenever the row-major flattening of a matrix is globally sorted, classic binary search works directly on `[0, m * n - 1]`.
- **Key operations & costs:**
  - Coordinate projection `k -> (k // n, k % n)` via `divmod(k, n)`: `O(1)`
  - Matrix cell read `matrix[row][col]`: `O(1)`
  - Overall: `O(log(m * n))` time, `O(1)` extra space
- **Python toolkit:** This problem uses only Python built-ins—no standard library imports are needed:
  - `divmod(mid, columns)`: computes both quotient (`row = mid // columns`) and remainder (`column = mid % columns`) in a single built-in call.
  - `len(matrix)` and `len(matrix[0])`: retrieve `rows` (`m`) and `columns` (`n`) in `O(1)` (safe because constraints guarantee `m, n >= 1`).

---

## 2. Problem Reframing
- **In plain English:** You are given a rectangular grid whose entries are globally sorted if you read it left-to-right, top-to-bottom like lines of text. Decide whether `target` appears anywhere in the grid in logarithmic time.
- **Input → Output:** Given an `m × n` integer matrix `matrix` (`m, n >= 1`) with non-decreasing rows and strictly increasing transitions across row boundaries, plus an integer `target`, return `True` if `target` exists in `matrix`, else `False`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Values never decrease across a row" **and** "first value of each row is strictly greater than the last value of the row above it" | Strong global ordering: concatenating all rows yields one completely sorted 1D sequence. |
| "Your solution must run in `O(log(m * n))` time" | Directly signals binary search over `m * n` elements (equivalently `O(log m + log n)` via two binary searches). |
| `1 <= m, n <= 100`, every row has equal length `n` | Rectangular shape lets you map `mid` to `(row, col)` in `O(1)` via division and modulo by `n`. |

**What this rules out:**
- **Flattening into a new list (`O(m * n)` time & space):** Building a flat copy costs linear time in total cells before binary search even starts, violating `O(log(m * n))`.
- **Staircase search from top-right (`O(m + n)`):** Needed when rows and columns are sorted independently without the strict cross-row guarantee (like LC 240), but slower than `O(log(m * n))` here.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either scan every cell row-by-row (`O(m * n)`), or flatten `matrix` into a 1D Python list and call binary search on it.
- **Counterexample / Bottleneck:** On a `100 × 100` matrix (`10,000` cells) where `target` is absent or in the bottom-right corner, both scanning and flattening perform `10,000` operations (`O(m * n)`), whereas virtual-index binary search inspects at most `ceil(log2(10,000)) = 14` cells in `O(1)` space.
- **Secondary trap (dividing by `rows` instead of `columns`):** Mapping `mid` with `divmod(mid, rows)` breaks on every non-square matrix (e.g., `3 × 4`), throwing `IndexError` or reading the wrong cell. Each row contains `columns` elements, so you always divide by `columns`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** The problem's two sortedness rules together mean that for any two flattened positions `k1 < k2`, `cell(k1) <= cell(k2)`. The 2D layout is purely a visual wrap—you can run standard 1D binary search on indices `0` through `m * n - 1` and translate only the single `mid` index you actually inspect.
- **State / Invariant:**
  - `left` and `right` represent an inclusive range `[left, right]` of virtual 1D indices within `[0, rows * columns - 1]`.
  - **Invariant:** If `target` exists in `matrix`, its virtual index `r * columns + c` lies inside `[left, right]`.
- **Transition / Progression:** At each step, inspect `value = matrix[mid // columns][mid % columns]`:
  - If `value == target`, return `True`.
  - If `value < target`, every cell at index `<= mid` is too small → `left = mid + 1`.
  - If `value > target`, every cell at index `>= mid` is too large → `right = mid - 1`.
  - Each step cuts `[left, right]` in half until found or empty (`left > right`).

---

## 6. Visual Dry Run
Input: `matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]`, `target = 3` (Example 1)

```text
rows = 3, columns = 4  ->  virtual indices [0..11]
Virtual view:
  idx:   0  1  2  3 |  4   5   6   7 |  8   9  10  11
  val:  [1, 3, 5, 7 | 10, 11, 16, 20 | 23, 30, 34, 60]
         row 0        row 1            row 2

Step 1: left = 0, right = 11 -> mid = 5
  divmod(5, 4) = (1, 1) -> matrix[1][1] = 11 > 3 -> right = 4

Step 2: left = 0, right = 4  -> mid = 2
  divmod(2, 4) = (0, 2) -> matrix[0][2] = 5  > 3 -> right = 1

Step 3: left = 0, right = 1  -> mid = 0
  divmod(0, 4) = (0, 0) -> matrix[0][0] = 1  < 3 -> left  = 1

Step 4: left = 1, right = 1  -> mid = 1
  divmod(1, 4) = (0, 1) -> matrix[0][1] = 3 == 3 -> return True
```

---

## 7. Implementation Blueprint
1. **Initialize:** Extract `rows = len(matrix)` and `columns = len(matrix[0])`. Set inclusive bounds `left = 0` and `right = rows * columns - 1`.
2. **Main loop:** While `left <= right`, compute `mid = (left + right) // 2` and project it to `(row, column) = divmod(mid, columns)`.
3. **Update / Transition:** Read `value = matrix[row][column]`. If `value == target`, return `True`; if `value < target`, set `left = mid + 1`; else set `right = mid - 1`.
4. **Finalize:** If the loop exits without a match, return `False`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `1 × 1` matrix (`[[5]]`): `left = right = 0`, `divmod(0, 1) = (0, 0)`, single iteration handles both match and mismatch cleanly.
  - Single row (`1 × n`) or single column (`m × 1`): `divmod(mid, n)` gives `(0, mid)` for a single row and `(mid, 0)` for a single column without any special cases.
  - `target` smaller than `matrix[0][0]` or larger than `matrix[-1][-1]`: binary search terminates naturally with `left > right` and returns `False`.
- **Implementation traps:**
  - **Dividing by `rows` instead of `columns`:** Always use `columns` (`n`) as the stride when mapping a 1D index to `(row, col)`.
  - **Off-by-one on `right`:** Initializing `right = rows * columns` instead of `rows * columns - 1` with `while left <= right` causes an `IndexError` when `target` exceeds the maximum element.
  - **Unnecessary two-stage binary search bugs:** Doing a row search first and a column search second works in the same `O(log m + log n) = O(log(m * n))` time, but introduces extra boundary logic for selecting the candidate row—the single virtual 1D search is cleaner and less error-prone.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `704. Binary Search` | `run 704` | Identical 1D binary search algorithm; here we simply add the `O(1)` `divmod(mid, columns)` coordinate mapping. |
| `378. Kth Smallest Element in a Sorted Matrix` | Not in repo | Has a weaker ordering (rows and columns are sorted, but row `i + 1` can start smaller than row `i` ends), so virtual 1D flattening no longer works. |
| `34. Find First and Last Position of Element in Sorted Array` | Not in repo | Contrasts inclusive exact-match binary search (returning a boolean) with half-open boundary binary search for duplicates. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Which two sortedness properties in the prompt guarantee that the 2D matrix can be treated as a single sorted 1D array?
2. Given an `m × n` matrix and a 1D index `mid`, should you divide by `m` (rows) or `n` (columns) to recover `(row, col)`, and why?
3. Why does flattening the matrix into a Python list first violate the required time complexity even if you binary-search the flat list afterward?

</details>
