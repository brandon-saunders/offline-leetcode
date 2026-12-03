# Preface: 54. Spiral Matrix

> **Topic:** `math-and-geometry` · **Difficulty:** Medium · **Core Pattern:** Four Shrinking Boundaries (Layer-by-Layer Traversal)

---

## 1. Prerequisites & Core Concepts
### Bounding-Box / Four-Pointer Matrix Traversal
- **What it is:** A way to peel concentric rectangular layers off an $m \times n$ matrix by tracking four inclusive indices — `top`, `bottom`, `left`, and `right` — that enclose the unvisited inner sub-rectangle.
- **How it works:** Each outer-loop iteration walks the perimeter of the current sub-rectangle in clockwise order:
  1. Top edge (`row = top`, `col` from `left` to `right`) → shrink `top += 1`
  2. Right edge (`col = right`, `row` from `top` to `bottom`) → shrink `right -= 1`
  3. Bottom edge (`row = bottom`, `col` from `right` down to `left`) → shrink `bottom -= 1`
  4. Left edge (`col = left`, `row` from `bottom` down to `top`) → shrink `left += 1`
  Because the first two legs shrink `top` and `right` *mid-iteration*, the bottom and left legs must check that rows (`top <= bottom`) and columns (`left <= right`) still remain before running.
- **Key operations & costs:**
  - Visiting every cell once: $O(m \cdot n)$ time.
  - Auxiliary state (four integer boundary indices): $O(1)$ space (excluding the $O(m \cdot n)$ output list).
- **Python toolkit:** This problem uses only Python built-ins (no stdlib imports required):
  - `range(left, right + 1)`: inclusive forward sweep (`left` through `right`).
  - `range(right, left - 1, -1)`: inclusive backward sweep (`right` down to `left`); note the `- 1` stop argument because Python's `range` excludes the stop value.
  - `result.append(...)`: $O(1)$ amortized append to build the output sequence.

---

## 2. Problem Reframing
- **In plain English:** Walk through an $m \times n$ rectangular grid starting at the top-left corner, circling clockwise along the outer border and spiraling inward layer by layer, collecting every cell's value once.
- **Input → Output:** An $m \times n$ integer matrix `matrix` (`1 <= m, n <= 10`) → a 1D list of length $m \cdot n$ containing all elements in clockwise spiral order.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "traverse the outer boundary, then continue inward" | Concentric rectangular layers — four shrinking boundaries (`top`, `bottom`, `left`, `right`) model the unvisited region directly. |
| Rectangular `m x n` matrix (not guaranteed square!) | The innermost layer can collapse into a single horizontal strip (`1 × k`) or single vertical strip (`k × 1`), so you **must** guard the return legs (bottom row and left column). |
| `1 <= m, n <= 10`, `-100 <= matrix[i][j] <= 100` | Every value (including `0` and negatives) is valid data, so you shouldn't mutate the matrix with value sentinels; four pointers keep auxiliary space at $O(1)$ without mutating input. |

**What this rules out:**
- **`visited` boolean grid simulation:** Works in $O(m \cdot n)$ time, but uses $O(m \cdot n)$ extra space just to detect turns when four integers suffice.
- **Modifying `matrix` in place with a sentinel value (like `None` or `999`):** Mutates caller-owned input unnecessarily and breaks if the caller still needs `matrix`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Write the four `for` loops inside `while top <= bottom and left <= right:` **without** checking `if top <= bottom:` before the bottom-row sweep or `if left <= right:` before the left-column sweep.
- **Counterexample / Bottleneck:**
  - **Single remaining row (`1 × 3` matrix `[[1, 2, 3]]`):** `top=0, bottom=0, left=0, right=2`.
    1. Top row reads `1, 2, 3`, then increments `top` to `1`. Now `top > bottom`!
    2. Right col (`range(1, 1)`) does nothing, decrements `right` to `1`.
    3. Without `if top <= bottom:`, the bottom-row loop (`range(1, -1, -1)`) runs on `row = bottom = 0` and appends **`2, 1` a second time**, returning `[1, 2, 3, 2, 1]`!
  - **Single remaining column (`3 × 1` matrix `[[1], [2], [3]]`):** `top=0, bottom=2, left=0, right=0`.
    1. Top row reads `1`, `top = 1`.
    2. Right col reads `2, 3`, `right = -1`. Now `left > right`!
    3. Bottom row (`range(-1, -1, -1)`) is empty, `bottom = 1`.
    4. Without `if left <= right:`, the left-column loop (`range(1, 0, -1)`) runs on `col = left = 0` and appends **`2` a second time**, returning `[1, 2, 3, 2]`!

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** After traversing one complete edge of the unvisited rectangle, that entire row or column is permanently finished and can be sliced off by moving its boundary inward by `1`. The remaining unvisited cells always form a smaller axis-aligned rectangle `[top..bottom] × [left..right]`.
- **State / Invariant:**
  - At the start of each step, **every cell strictly inside** `top <= r <= bottom` and `left <= c <= right` is unvisited, and **every cell outside** that box has already been appended to `result` in spiral order.
  - Because `top` advances after the top sweep and `right` retreats after the right sweep, the invariant stays valid only if we verify the box hasn't collapsed vertically (`top <= bottom`) before sweeping the bottom edge, and hasn't collapsed horizontally (`left <= right`) before sweeping the left edge.
- **Transition / Progression:** Each full pass shrinks the height by up to 2 and the width by up to 2. Since `top` increases or `right` decreases on every loop iteration, termination is strictly guaranteed in $\lceil \min(m, n) / 2 \rceil$ layers.

---

## 6. Visual Dry Run
Trace on Example 2: `matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]` ($3 \times 4$).

```text
Init: top=0, bottom=2, left=0, right=3, result=[]

Layer 1 (top=0 <= 2, left=0 <= 3):
  1. Top row (r=0, c=0..3)   : append [1, 2, 3, 4]  -> top = 1
  2. Right col (c=3, r=1..2) : append [8, 12]       -> right = 2
  3. top<=bottom (1<=2) YES  :
     Bottom row (r=2, c=2..0): append [11, 10, 9]   -> bottom = 1
  4. left<=right (0<=2) YES  :
     Left col (c=0, r=1..1)  : append [5]           -> left = 1
  result = [1, 2, 3, 4, 8, 12, 11, 10, 9, 5]

Layer 2 (top=1 <= 1, left=1 <= 2):  <-- innermost 1x2 horizontal strip!
  1. Top row (r=1, c=1..2)   : append [6, 7]        -> top = 2
  2. Right col (c=2, r=2..1) : empty range          -> right = 1
  3. top<=bottom (2<=1) NO!  : SKIP bottom row (prevents re-reading 6!)
  4. left<=right (1<=1) YES  :
     Left col (c=1, r=1..2 step -1): empty range    -> left = 2

Loop ends (top=2 > bottom=1).
Final result: [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
```

---

## 7. Implementation Blueprint
1. **Initialize:** Set `top = 0`, `bottom = len(matrix) - 1`, `left = 0`, `right = len(matrix[0]) - 1`, and an empty `result` list.
2. **Layer loop:** Repeat while `top <= bottom and left <= right`:
   - **Top row:** Iterate `col` from `left` through `right` inclusive, appending `matrix[top][col]`; then increment `top`.
   - **Right column:** Iterate `row` from `top` through `bottom` inclusive, appending `matrix[row][right]`; then decrement `right`.
   - **Bottom row (guarded):** If `top <= bottom`, iterate `col` from `right` down to `left` inclusive, appending `matrix[bottom][col]`; then decrement `bottom`.
   - **Left column (guarded):** If `left <= right`, iterate `row` from `bottom` down to `top` inclusive, appending `matrix[row][left]`; then increment `left`.
3. **Finalize:** Return `result`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `1 × 1` matrix (`[[7]]`): top sweep reads `7`, `top` becomes `1`, remaining three sweeps are skipped or empty → `[7]`.
  - `1 × n` single row and `m × 1` single column: the direct stress tests for the `top <= bottom` and `left <= right` guards.
  - Wide (`3 × 4`) vs. tall (`4 × 3`) matrices: innermost layer reduces to a horizontal vs. vertical strip respectively.
- **Implementation traps:**
  - **Off-by-one in backward `range`:** Writing `range(right, left, -1)` skips index `left`, and `range(bottom, top, -1)` skips index `top`. Always use `left - 1` and `top - 1` as the exclusive stop.
  - **Forgetting to shrink boundaries immediately after each edge:** If you defer `top += 1` until the end of the `while` loop, the right column starts at `(top, right)` and duplicates the top-right corner!
  - **Omitting either guard (`top <= bottom` or `left <= right`):** Passes on square matrices (e.g., `3 × 3`) and silently fails on rectangular matrices!

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `59. Spiral Matrix II` | Not in repo | The direct inverse: writes `1..n²` into a square `n × n` matrix in clockwise spiral order (where square symmetry also allows zero-sentinel direction simulation). |
| `48. Rotate Image` | `run 48` | Another 2D matrix problem with $O(1)$ auxiliary space that can be visualized as concentric rectangular boundaries. |
| `73. Set Matrix Zeroes` | `run 73` | Another $O(1)$ auxiliary-space matrix algorithm that eliminates an $O(m \cdot n)$ helper table through careful indexing. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why do the bottom-row and left-column passes need explicit `top <= bottom` and `left <= right` checks, whereas the top-row and right-column passes do not?
2. Give two minimal matrix dimensions — one that breaks if `if top <= bottom:` is missing, and one that breaks if `if left <= right:` is missing.
3. Why must `top += 1` happen right after the top-row loop rather than at the bottom of the `while` loop?

</details>
