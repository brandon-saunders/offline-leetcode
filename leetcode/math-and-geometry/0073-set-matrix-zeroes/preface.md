# Preface: 73. Set Matrix Zeroes

> **Topic:** `math-and-geometry` · **Difficulty:** Medium · **Core Pattern:** In-Place Matrix Header Markers

---

## 1. Prerequisites & Core Concepts
### In-Place State Encoding in a 2D Matrix
- **What it is:** Reusing existing cells of the input matrix—specifically its first row (`matrix[0][*]`) and first column (`matrix[*][0]`)—as boolean flag arrays so you don't allocate extra `O(m + n)` storage.
- **How it works:** Whether an interior cell `(r, c)` should be cleared depends only on two bits of information: "did row `r` originally contain a `0`?" and "did column `c` originally contain a `0`?" By writing `0` into `matrix[r][0]` and `matrix[0][c]` during a marking pass, the matrix itself records those flags for free.
- **Key operations & costs:**
  - Border scan (row `0` and column `0`): `O(m + n)` time, `O(1)` space
  - Interior marking pass (`1..m-1` × `1..n-1`): `O(m * n)` time, `O(1)` space
  - Interior clearing pass + final border clearing: `O(m * n)` time, `O(1)` space
- **Python toolkit:** This problem uses only Python built-ins (`list`, `any`, `range`).
  - `any(val == 0 for val in matrix[0])` and `any(matrix[r][0] == 0 for r in range(rows))` cleanly capture the original first-row and first-column zero flags in `O(1)` extra space with short-circuiting.
  - Because `matrix` must be modified in place and the function returns `None`, overwrite cells via indexed assignment (`matrix[r][c] = 0`) rather than rebinding `matrix`.

---

## 2. Problem Reframing
- **In plain English:** Given an `m × n` integer grid, find every cell that is *initially* `0` and zero out its entire row and column in place—without letting newly written zeroes cascade and wipe out additional rows or columns.
- **Input → Output:** Given `matrix: list[list[int]]` (`1 <= m, n <= 200`), mutate `matrix` in place and return `None` using `O(1)` auxiliary space.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Newly written zeroes do not trigger additional clearing" | You must separate **observation** (recording which rows/columns originally had zeroes) from **mutation** (writing the new zeroes). |
| `1 <= m, n <= 200` and Follow-up: "Can you achieve constant auxiliary space?" | Time can easily be `O(m * n)`, so the real puzzle is eliminating the `O(m + n)` row/column marker sets by storing markers inside the matrix itself. |
| `-2**31 <= matrix[i][j] <= 2**31 - 1` | Every 32-bit integer value is legal input, so you cannot safely pick a magic numeric sentinel (like `-1` or `-10**9`) to distinguish old zeroes from new ones. |

**What this rules out:**
- **BFS / DFS flood-fill from zeroes:** Zeroing spreads across entire rows and columns (not 4-directional adjacency) and must NOT chain from newly written zeroes.
- **Magic numeric sentinel values:** Because inputs span the full signed 32-bit integer range, any integer sentinel can collide with real input data.
- **Full matrix copy (`O(m * n)` space) or row/col hash sets (`O(m + n)` space):** Both are valid baselines, but neither satisfies the `O(1)` auxiliary-space follow-up.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either (a) zero out a row and column immediately as soon as you see a `0`, or (b) use `matrix[0][0]` as a shared marker for both row `0` and column `0` without saving their original states first.
- **Counterexample / Bottleneck:**
  - **Immediate clearing fails on Example 1:**
    - Input `[[1, 1, 1], [1, 0, 1], [1, 1, 1]]`.
    - Clearing row `1` and col `1` upon visiting `(1, 1)` turns `(1, 2)` into `0`.
    - When the loop later visits `(1, 2)`, it mistakes that newly written `0` for an original `0` and wipes column `2` too—destroying the whole matrix.
  - **Overloading `matrix[0][0]` without separate border flags fails on `[[1, 0], [1, 1]]`:**
    - `(0, 1) == 0` means row `0` should be cleared, NOT column `0`.
    - If you mark `matrix[0][0] = 0` to record row `0` and later treat `matrix[0][0] == 0` as "clear column `0`," you falsely wipe `(1, 0)` to `0` (producing `[[0, 0], [0, 0]]` instead of `[[0, 0], [1, 0]]`).

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Once you save just two booleans—`clear_top` (whether row `0` originally had a `0`) and `clear_left` (whether column `0` originally had a `0`)—you no longer need the original values of row `0` and column `0` to decide their fate! Row `0` and column `0` are now completely free to act as your `O(1)`-space marker arrays for all interior rows `1..m-1` and columns `1..n-1`.
- **State / Invariant:**
  - `clear_top` / `clear_left`: Immutable booleans recording whether row `0` / col `0` contained any original `0`.
  - After the marking pass: for every `r >= 1`, `matrix[r][0] == 0` iff row `r` originally had a `0` (either at `(r, 0)` itself or in `1..n-1`). Similarly, for every `c >= 1`, `matrix[0][c] == 0` iff column `c` originally had a `0`.
- **Transition / Progression:**
  - You MUST update the **interior** (`r >= 1, c >= 1`) *before* zeroing row `0` and column `0`. Zeroing row `0` or column `0` early would overwrite the markers before interior cells read them!

---

## 6. Visual Dry Run
Trace on Example 1: `matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]`

```text
Step 1: Check original first row & first column
  row 0 = [1, 1, 1] -> clear_top  = False
  col 0 = [1, 1, 1] -> clear_left = False

Step 2: Scan interior (r in 1..2, c in 1..2) and mark row 0 / col 0
  (1, 1) == 0  -->  set matrix[1][0] = 0 and matrix[0][1] = 0
  Matrix after marking:
    [ 1,  0*, 1 ]    (* = newly written marker)
    [ 0*, 0,  1 ]
    [ 1,  1,  1 ]

Step 3: Clear interior using markers (r in 1..2, c in 1..2)
  (1, 1): marker row1=0 or col1=0 -> 0
  (1, 2): marker row1=0           -> 0
  (2, 1): marker col1=0           -> 0
  (2, 2): row2=1 and col2=1       -> stays 1
  Matrix after interior clear:
    [ 1, 0, 1 ]
    [ 0, 0, 0 ]
    [ 1, 0, 1 ]

Step 4: Clear first row / first col from saved flags
  clear_top  is False -> leave row 0 alone
  clear_left is False -> leave col 0 alone
  Final: [[1, 0, 1], [0, 0, 0], [1, 0, 1]]
```

*(In Example 2 `[[0,1,2,0],[3,4,5,2],[1,3,1,5]]`, Step 1 captures `clear_top = True` and `clear_left = True`, Step 2 finds no interior zeroes, Step 3 zeroes col 3 via existing `matrix[0][3] == 0`, and Step 4 finally zeroes all of row 0 and col 0.)*

---

## 7. Implementation Blueprint
1. **Initialize:** Read `rows = len(matrix)` and `cols = len(matrix[0])`. Compute two booleans: `clear_top` (any `0` in row `0`) and `clear_left` (any `0` in column `0`).
2. **Marking pass (interior only):** Loop `r` from `1` to `rows - 1` and `c` from `1` to `cols - 1`. Whenever `matrix[r][c] == 0`, set both `matrix[r][0] = 0` and `matrix[0][c] = 0`.
3. **Clearing pass (interior only):** Loop `r` from `1` to `rows - 1` and `c` from `1` to `cols - 1`. If `matrix[r][0] == 0` or `matrix[0][c] == 0`, set `matrix[r][c] = 0`.
4. **Finalize (borders last):** If `clear_top` is true, set every cell in row `0` to `0`. If `clear_left` is true, set every cell in column `0` to `0`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single row (`1 × n`) or single column (`m × 1`): the interior loops `range(1, rows)` / `range(1, cols)` execute zero times, and Step 4 (`clear_top` / `clear_left`) handles the entire matrix cleanly.
  - `1 × 1` matrix (`[[0]]` or `[[5]]`): both flags reflect `matrix[0][0] == 0` and leave `[[0]]` or `[[5]]` intact.
  - Zero at `(0, 0)`: sets both `clear_top = True` and `clear_left = True`, guaranteeing both row `0` and col `0` are cleared at the end.
- **Implementation traps:**
  - **Clearing row 0 / col 0 before the interior:** Destroys the markers stored in row 0 / col 0, causing every interior cell to be zeroed out.
  - **Starting the interior pass at `0` instead of `1`:** Including `r = 0` or `c = 0` in the clearing pass corrupts markers while reading them (e.g., if `matrix[0][0] == 0`, clearing `matrix[0][c]` on row `0` marks every column as zero!).
  - **Returning a new matrix instead of mutating in place:** The caller inspects `matrix` directly and expects `None` to be returned.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `48. Rotate Image` | `run 48` | Another in-place `O(1)`-space 2D matrix transformation where operation ordering prevents overwriting unread values. |
| `41. First Missing Positive` | Not in repo | Same core trick of repurposing the input structure itself as in-place presence markers to achieve `O(1)` extra space. |
| `442. Find All Duplicates in an Array` | Not in repo | Encodes visited flags directly inside the input array instead of allocating an `O(n)` hash set. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why do we need separate `clear_top` and `clear_left` booleans instead of relying solely on `matrix[0][0]`?
2. What breaks if you zero out row `0` and column `0` *before* running the interior clearing pass?
3. Why does a matrix cell at `(r, 0)` that was originally `0` still cause row `r` to be cleared during the interior pass even though the marking pass only scans `c >= 1`?

</details>
