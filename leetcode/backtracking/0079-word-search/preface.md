# Preface: 79. Word Search

> **Topic:** `backtracking` · **Difficulty:** Medium · **Core Pattern:** Grid DFS Backtracking with In-Place Visited Marking & Frequency Pruning

---

## 1. Prerequisites & Core Concepts
### Grid DFS Backtracking (Path-Scoped Visited State)
- **What it is:** A depth-first search across a 2D grid where each recursive call matches one character `word[index]` at cell `(r, c)` and explores its four orthogonal neighbors (`(r+1, c)`, `(r-1, c)`, `(r, c+1)`, `(r, c-1)`).
- **How it works:** Unlike standard graph traversal (where a node is visited once globally), here a cell is only forbidden *along the current active path*. Marking `board[r][c]` in place with a non-letter sentinel (such as `"#"`) before recursing and restoring its original character upon returning enforces the "no cell reuse" rule in **O(1) extra space** while letting other paths reuse that cell later.
- **Key operations & costs:**
  - Bounds check + character match: O(1)
  - In-place mark (`board[r][c] = "#"`) and restore (`board[r][c] = saved`): O(1)
  - Four-neighbor branching: up to 4 directions at depth 0, at most 3 valid unvisited directions at every deeper step (cannot step back onto the parent cell)

### Frequency Pre-Check (Early Feasibility Pruning)
- **What it is:** Comparing character counts in `board` against character counts in `word` before starting any DFS.
- **How it works:** A valid path uses each cell at most once, so `board` must contain at least as many copies of every letter (case-sensitive) as `word` requires — and at least `len(word)` cells total. Rejecting impossible inputs up front takes O(m · n + L) time and eliminates worst-case exponential searches on grids missing a rare letter.
- **Key operations & costs:**
  - Build board and word frequency counters: O(m · n + L)
  - Compare required vs. available counts: O(min(L, 52)) = O(1)
- **Python toolkit:**
```python
from collections import Counter
```
  - `Counter(ch for row in board for ch in row)` tallies every character on the 2D grid in one pass; accessing a missing key `available[ch]` cleanly returns `0` without raising `KeyError`.
  - Use short-circuiting boolean `or` across the 4 neighbor calls (and `any(...)` across starting cells) so search stops immediately once a full match is found.
  - Because `board` holds only ASCII English letters, `"#"` can never match any character in `word`, so the single check `board[r][c] != word[index]` simultaneously detects both wrong letters and already-visited cells!

---

## 2. Problem Reframing
- **In plain English:** Determine whether a target string `word` can be traced out on an `m × n` grid of case-sensitive letters by starting at any cell and moving step-by-step to orthogonally adjacent cells without visiting any cell more than once in the same path.
- **Input → Output:** A 2D list of single-character strings `board` (`1 <= m, n <= 6`) and a string `word` (`1 <= len(word) <= 15`) → `bool` (`True` if at least one valid simple path spells `word`, `False` otherwise).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Consecutive cells must share an edge ... cannot use the same cell twice" | Simple-path search on a 2D grid → DFS backtracking with path-scoped visited rollback. |
| `1 <= m, n <= 6` and `1 <= len(word) <= 15` | Very small grid and word length point straight to exponential backtracking O(m · n · 3ᴸ) (with pruning) rather than polynomial graph shortest-path algorithms. |
| "Return whether `word` can be spelled" (boolean existence) | Short-circuit as soon as any branch returns `True` — no need to enumerate all matching paths. |
| "Letter case matters" | Character comparisons and frequency counters must remain case-sensitive (`'a'` ≠ `'A'`). |

**What this rules out:**
- **Standard BFS / global-visited DFS:** Standard BFS cannot cleanly track per-path visited cells without copying the path/visited set into every queue entry, and a global `visited` set falsely blocks valid alternate paths.
- **Dynamic programming on `(r, c, index)`:** Whether `(r, c)` can finish `word[index:]` depends on *which* cells were already used earlier in the path, so `(r, c, index)` does not have the Markov property needed for memoization.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Two classic traps derail initial solutions:
  1. **Using a global `visited` set without unmarking on backtrack:** Treats the problem like flood-fill (`Number of Islands`).
  2. **Copying a `visited` set on every recursive step** (`visited | {(r, c)}`) and skipping frequency pruning.
- **Counterexample / Bottleneck:**
  - **Global `visited` failure:** Consider the 1×4 board `[["A", "A", "A", "B"]]` and `word = "AAB"`.
    - Starting DFS at `(0, 0)='A'` matches `word[0]`, moves right to `(0, 1)='A'` matching `word[1]`, then hits `(0, 2)='A' != 'B'` and fails.
    - If `(0, 1)` stays marked in a global `visited` set, the next outer-loop start at `(0, 1)` is skipped — missing the true path `(0, 1) -> (0, 2) -> (0, 3)` and wrongly returning `False`!
  - **Missing pruning bottleneck:** On a `6 × 6` grid filled entirely with `'A'`s and `word = "AAAAAAAAAAAAAAB"` (14 `'A'`s followed by `'B'`), unpruned DFS explores millions of 14-step paths across all 36 starts before discovering `'B'` does not exist on the board. A `Counter` pre-check catches `available['B'] == 0 < 1` in ~50 operations.
  - **Copying `visited` sets:** Inflates time to O(m · n · L · 3ᴸ) and space to O(L²) instead of O(L) with in-place `"#"` marking.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** A cell is unavailable *only while it sits on the active recursion stack*. Overwriting `board[r][c]` with `"#"` on entry and restoring it on exit makes the grid itself the visited tracker in O(1) space and merges the "already visited?" check into `board[r][c] != word[index]`.
- **State / Invariant:**
  - `dfs(r, c, index)`: returns `True` iff there exists a simple path starting at `(r, c)` that uses only currently unmarked cells and spells `word[index:]`.
  - **Board-restoration invariant:** Every cell currently set to `"#"` corresponds 1-to-1 with `word[0 .. index - 1]` on the active call stack, and `dfs` always restores `board[r][c]` to its original character before returning (whether it found a match or failed).
- **Transition / Progression:**
  - Check bounds and `board[r][c] == word[index]`; if either fails, return `False`.
  - If `index == len(word) - 1`, the final letter matched — return `True`.
  - Save `board[r][c]`, mark it `"#"`, short-circuit `or` over the 4 orthogonal neighbors with `index + 1`, restore `board[r][c]`, and return the boolean result.

---

## 6. Visual Dry Run
Input: `word = "ABCCED"`, board:
```text
Row 0: A  B  C  E
Row 1: S  F  C  S
Row 2: A  D  E  E
```

Pre-check: `len(word) = 6 <= 12`, and board counts cover `{'A':1, 'B':1, 'C':2, 'E':1, 'D':1}` → pass.

```text
Start (0,0), idx=0 ('A'): matches! Mark (0,0)='#'
  down  (1,0)='S' != 'B' -> False
  up    (-1,0) OOB       -> False
  right (0,1), idx=1 ('B'): matches! Mark (0,1)='#'
    down  (1,1)='F' != 'C' -> False
    up    (-1,1) OOB       -> False
    right (0,2), idx=2 ('C'): matches! Mark (0,2)='#'
      down  (1,2), idx=3 ('C'): matches! Mark (1,2)='#'
        down  (2,2), idx=4 ('E'): matches! Mark (2,2)='#'
          down  (3,2) OOB       -> False
          up    (1,2)='#'!='D'  -> False   <-- sentinel blocks reusing (1,2)!
          right (2,3)='E'!='D'  -> False
          left  (2,1), idx=5 ('D'): matches & idx == len(word)-1 -> RETURN True!
        restore (2,2)='E' -> returns True
      restore (1,2)='C'   -> returns True
    restore (0,2)='C'     -> returns True
  restore (0,1)='B'       -> returns True
restore (0,0)='A'         -> returns True
```

**Key decision highlighted:** At `(2, 2)` looking for `'D'`, stepping back up to `(1, 2)` immediately sees `"#"` and fails `board[r][c] != word[index]`, preventing cell reuse without a separate `visited` set. Every marked cell is cleanly restored on unwind.

---

## 7. Implementation Blueprint
1. **Early pruning checks:**
   - Compute `rows = len(board)` and `cols = len(board[0])`. If `len(word) > rows * cols`, return `False`.
   - Build a `Counter` of all characters in `board` and a `Counter` of `word`. If any character's required count exceeds its available board count, return `False`.
2. **Define `dfs(r, c, index)`:**
   - Reject immediately (`return False`) if `(r, c)` is out of bounds or `board[r][c] != word[index]`.
   - Accept immediately (`return True`) if `index == len(word) - 1`.
3. **Mark, explore, restore:**
   - Save `board[r][c]` in a local variable and overwrite `board[r][c] = "#"`.
   - Evaluate `dfs` on the four orthogonal neighbors with `index + 1`, combining them with short-circuiting `or`.
   - Restore `board[r][c]` to the saved character (even when `found` is `True`, to avoid mutating the caller's input grid).
   - Return `found`.
4. **Finalize:**
   - Try `dfs(r, c, 0)` from every cell `(r, c)` in the grid; return `True` on the first match, or `False` if no start succeeds.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single-cell grid & single-letter word (`board = [["A"]], word = "A"`): `index == len(word) - 1` triggers immediately on the first call, returning `True` without needing any valid neighbor.
  - `len(word) > m * n`: caught immediately in O(1) before even scanning frequencies.
  - Case sensitivity (`board = [["a"]], word = "A"`): must return `False`.
- **Implementation traps:**
  - **Checking `index == len(word)` *after* exploring neighbors (instead of `index == len(word) - 1` on match):** Works only if you allow stepping out-of-bounds to hit the base case; if you guard neighbor bounds before recursing, a `1 × 1` grid with `word = "A"` has zero in-bounds neighbors and would wrongly return `False`! Checking `index == len(word) - 1` right after confirming `board[r][c] == word[index]` handles `1 × 1` cleanly.
  - **Forgetting to restore `board[r][c]` on early `return True`:** Leaves `"#"` mutated in the caller's input matrix. Capture `found = (...)`, restore `board[r][c]`, then `return found`.
  - **Using a sentinel that could appear in `word`:** Stick to a non-alphabetic character like `"#"` (never an uppercase/lowercase letter).
  - **Skipping the frequency pre-check:** Passes small tests, but risks TLE on adversarial homogeneous grids where the final character of `word` is absent or scarce.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `212. Word Search II` | `run 212` | Multi-word extension on a grid; combines this exact in-place DFS backtracking with a Trie to search all words simultaneously. |
| `200. Number of Islands` | `run 200` | Also uses 4-directional grid DFS with in-place marking, but visits each cell globally once (no backtracking/restoration needed). |
| `329. Longest Increasing Path in a Matrix` | `run 329` | Grid DFS where strictly increasing values guarantee a DAG (no cycles), allowing DP memoization instead of path-scoped backtracking. |
| `51. N-Queens` | `run 51` | Another 2D board backtracking problem where constraints are marked before recursion and undone on backtrack. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does a global `visited` set break Word Search, and what minimal board/word counterexample proves it?
2. Why is the time complexity per starting cell O(3ᴸ) rather than O(4ᴸ)?
3. Why is checking `index == len(word) - 1` right after matching `board[r][c]` safer for a `1 × 1` grid than waiting for `index == len(word)` after recursing into neighbors?

</details>
