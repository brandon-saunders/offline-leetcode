# Preface: 51. N-Queens

> **Topic:** `backtracking` · **Difficulty:** Hard · **Core Pattern:** Row-by-Row Backtracking with O(1) Conflict Sets

---

## 1. Prerequisites & Core Concepts
### Constraint-Satisfaction Backtracking
- **What it is:** A systematic depth-first search that assigns one variable at a time (here, one queen's column per row), immediately pruning any assignment that violates a constraint, and undoing the assignment when returning to explore alternatives.
- **How it works:** Because each row of an `n × n` board must contain **exactly one** queen (otherwise by the Pigeonhole Principle two queens would share a row), the problem collapses from placing `n` queens anywhere among `n²` squares to choosing a single column `col` for each row `0, 1, ..., n - 1`.
- **Key operations & costs:**
  - Place/remove a queen in the active state: O(1)
  - Render a completed `n`-queen board into `n` strings of length `n`: O(n²) per valid solution

### Diagonal Invariants & Hash Sets
- **What it is:** A coordinate-geometry trick that assigns a unique integer ID to every diagonal on a grid so diagonal occupancy can be checked in O(1) time with a hash set.
- **How it works:**
  - **Descending (main) diagonals (`\`):** Every step down-right increments both `row` and `col` by `+1`, so **`row - col` is constant** along the entire diagonal.
  - **Ascending (anti-) diagonals (`/`):** Every step down-left increments `row` by `+1` and decrements `col` by `-1`, so **`row + col` is constant** along the entire diagonal.
- **Key operations & costs:**
  - Membership test (`x in s`), insertion (`s.add(x)`), deletion (`s.remove(x)`): O(1) average
- **Python toolkit:**
  - This problem relies purely on Python built-ins (`set`, `list`, and `str`) — no standard-library imports are needed.
  - Use three `set[int]` objects (`cols`, `diag`, `anti_diag`) for O(1) conflict checks and rollback via `.add()` / `.remove()`.
  - Store chosen column indices in a `placement: list[int]` stack rather than mutating a 2D `n × n` grid; build row strings only when `row == n` using string repetition (`"." * col + "Q" + "." * (n - col - 1)`).
  - *(Bonus optimization note)* Since `n <= 9`, all three sets can also be packed into integer bitmasks using bit shifts (`<< 1`, `>> 1`) and `bit.bit_length() - 1` to iterate strictly over safe columns.

---

## 2. Problem Reframing
- **In plain English:** Place `n` queens on an `n × n` chessboard so that no two queens share the same row, the same column, or the same diagonal (in either direction). Produce every distinct valid board configuration.
- **Input → Output:** An integer `n` (`1 <= n <= 9`) → `list[list[str]]`, where each board is a list of `n` strings of length `n` using `'Q'` for a queen and `'.'` for an empty cell. When no valid arrangement exists (specifically `n = 2` or `n = 3`), return an empty list `[]`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Return every distinct valid board" | Full enumeration of all valid placements → backtracking (not a single-answer optimization). |
| `1 <= n <= 9` | Tiny board size signals exponential/factorial O(n!) search is expected and well within time limits. |
| "No two attack each other along row, column, and both diagonal directions" | Classic constraint-satisfaction problem; enforce row uniqueness structurally (one queen per row) and track the other three axes with O(1) state. |
| Exact `n` queens on an `n × n` grid | Pigeonhole Principle guarantees a 1-to-1 correspondence between rows and queens (and between columns and queens — a constrained permutation!). |

**What this rules out:**
- **Choosing `n` squares from all `n²` cells:** Ignores the one-queen-per-row invariant and wastes massive time testing same-row collisions.
- **Dynamic programming:** Queen attacks are non-local across all previous rows and depend on the exact set of occupied columns and diagonals, so subproblems do not collapse cleanly into small overlapping DP states.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either (1) treat the board as `n²` independent squares and try all $\binom{n^2}{n}$ subsets of `n` cells, or (2) place queens row by row but scan all previously placed queens (or walk outward along 4 board rays) to check if `(row, col)` is safe.
- **Counterexample / Bottleneck:**
  - Choosing `n` squares out of `n²` for `n = 9` inspects $\binom{81}{9} \approx 2.6 \times 10^{11}$ placements — completely intractable, whereas row-by-row backtracking inspects at most a few thousand nodes!
  - Even with row-by-row placement, scanning previously placed queens on every candidate square adds an extra O(n) factor per node (O(n · n!) total), whereas tracking `cols`, `row - col`, and `row + col` in sets reduces every safety check to three O(1) lookups.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Assign row `0`, then row `1`, ..., up to row `n - 1`. Because each call owns a unique row, row conflicts are impossible by construction. A square `(row, col)` is completely safe if and only if `col`, `row - col`, and `row + col` are all absent from their respective occupied sets.
- **State / Invariant:**
  - `row`: next row to place a queen in; rows `0 .. row - 1` each contain exactly one non-attacking queen.
  - `placement`: list of length `row` where `placement[r]` is the column of the queen placed in row `r`.
  - `cols`, `diag`, `anti_diag`: exact sets of columns, `r - c` values, and `r + c` values occupied by the `row` queens currently in `placement`.
- **Transition / Progression:**
  - At `row`, try every `col` from `0` to `n - 1`.
  - If `col` passes all three O(1) checks, add `col`, `row - col`, and `row + col` to the sets, push `col` to `placement`, and recurse on `row + 1`.
  - On return, undo all four mutations in reverse so the state matches the exact invariant before trying `col + 1`.
  - Reaching `row == n` means all `n` queens are placed safely; convert `placement` into board strings and save.

---

## 6. Visual Dry Run
Input: `n = 4`. Tracing the start of the search (first branch dead-ends, second branch finds Solution 1):

```text
row=0, try col=0  --> place (0,0) | cols={0}, d={0}, ad={0}
│ row=1: col 0 (col), col 1 (d=0) skipped
│ ├── try col=2   --> place (1,2) | cols={0,2}, d={0,-1}, ad={0,3}
│ │   row=2: col 0(col), col 1(ad=3), col 2(col), col 3(d=-1) -> ALL BLOCKED! Backtrack.
│ └── try col=3   --> place (1,3) | cols={0,3}, d={0,-2}, ad={0,4}
│     row=2: col 0(col), col 1 ok --> place (2,1) | cols={0,3,1}, d={0,-2,1}, ad={0,4,3}
│       row=3: col 0(col), col 1(col), col 2(d=1), col 3(col) -> ALL BLOCKED! Backtrack.
│     row=2: col 2(d=0), col 3(col) -> dead end. Backtrack all the way to row=0.

row=0, try col=1  --> place (0,1) | cols={1}, d={-1}, ad={1}
  row=1: col 0(ad=1), col 1(col), col 2(d=-1) skipped
  └── try col=3   --> place (1,3) | cols={1,3}, d={-1,-2}, ad={1,4}
      row=2: col 0 ok --> place (2,0) | cols={1,3,0}, d={-1,-2,2}, ad={1,4,2}
        row=3: col 0(col), col 1(col), col 2 ok --> place (3,2)
          row=4 == n  --> RECORD placement [1, 3, 0, 2]:
                          [".Q..", "...Q", "Q...", "..Q."]
```

**Key decision highlighted:** At `(2, 1)` under `col = 0` for row 0, `(3, 2)` is rejected in O(1) because `3 - 2 = 1` is already in `diag` from `(2, 1)`. No board scanning is needed.

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Create three empty sets: `cols`, `diag` (for `row - col`), and `anti_diag` (for `row + col`).
   - Create an empty `placement` list (storing one column index per row) and an empty `results` list.
2. **Base case (`row == n`):**
   - For each `col` in `placement`, format a string of `col` dots, `'Q'`, and `n - col - 1` dots.
   - Append the list of `n` formatted row strings to `results` and return.
3. **Explore columns in `row`:**
   - Iterate `col` from `0` to `n - 1`.
   - Compute `d = row - col` and `ad = row + col`.
   - If `col` is in `cols`, `d` is in `diag`, or `ad` is in `anti_diag`, skip this column.
   - Otherwise, add `col`, `d`, and `ad` to their respective sets, append `col` to `placement`, and recurse on `row + 1`.
4. **Backtrack & finalize:**
   - After the recursive call returns, pop `placement` and remove `col`, `d`, and `ad` from the three sets.
   - Invoke the recursion starting at `row = 0` and return `results`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `n = 1`: single valid board `[["Q"]]`.
  - `n = 2` and `n = 3`: no valid solution exists; the search naturally backtracks out of all branches and returns `[]`.
  - `n = 9`: largest allowed input (`352` valid boards); O(1) conflict checks keep runtime fast.
- **Implementation traps:**
  - **Mixing up diagonal formulas:** Both `row - col` and `row + col` are needed; using `abs(row - col)` is **wrong** because `(0, 1)` and `(1, 0)` both have `|r - c| = 1` yet lie on *different* descending diagonals (`-1` vs `+1`).
  - **Incomplete state rollback:** Removing from `cols` and `placement` while forgetting to remove `d` or `ad` from the diagonal sets silently poisons later valid branches.
  - **Mutating a shared 2D board string list without copying:** Keeping a lightweight `placement` integer list and constructing strings only at `row == n` avoids both aliasing bugs and wasted string allocations along failed branches.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `37. Sudoku Solver` | Not in repo | Another grid constraint-satisfaction backtracking problem using O(1) row/col/box sets, but stops at the first valid filled board. |
| `526. Beautiful Arrangement` | Not in repo | Also places one distinct choice per position via backtracking, checking a divisibility constraint instead of diagonal conflicts. |
| `46. Permutations` | `run 46` | N-Queens is fundamentally a permutation of columns `0..n-1` with additional diagonal pruning constraints. |
| `36. Valid Sudoku` | `run 36` | Uses the same O(1) hash-set constraint-tracking technique (rows, columns, sub-boxes) without backtracking search. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why do `row - col` and `row + col` uniquely identify every descending and ascending diagonal, and why would `abs(row - col)` break the algorithm?
2. Why does recursing row by row drop the search space from $\binom{n^2}{n}$ to O(n!)?
3. Why is it cleaner and faster to maintain a `placement: list[int]` stack and build strings only at `row == n` instead of updating an `n × n` board of characters at every step?

</details>
