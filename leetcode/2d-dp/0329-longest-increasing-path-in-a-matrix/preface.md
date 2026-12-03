# Preface: 329. Longest Increasing Path in a Matrix

> **Topic:** `2d-dp` · **Difficulty:** Hard · **Core Pattern:** DAG Longest Path (Kahn's Topological Peeling / Memoized DFS)

---

## 1. Prerequisites & Core Concepts
### Implicit Directed Acyclic Graph (DAG) on a Grid
- **What it is:** Viewing a 2D grid as a graph where each cell `(r, c)` is a vertex and a directed edge `(r, c) → (nr, nc)` exists whenever `(nr, nc)` is an orthogonal neighbor with a **strictly larger** value (`matrix[nr][nc] > matrix[r][c]`).
- **How it works:** Because every directed edge strictly increases cell values, no cycle can ever exist — you can never return to a previously visited value. That guarantees the grid induces a DAG, so longest paths are well-defined without needing a `visited` set for cycle detection.
- **Key operations & costs:**
  - Vertices: `V = m · n` · Edges: `E <= 4 · m · n` (`O(mn)` sparse graph)
  - Neighbor inspection per cell: `O(1)` (at most 4 directions)

### Kahn's Algorithm (Layer-by-Layer Topological Sort)
- **What it is:** A BFS-based topological sort that repeatedly peels off all nodes whose remaining `indegree` (number of unprocessed incoming edges) is `0`.
- **How it works:** Start with all local minima (`indegree == 0`) in a queue. Processing one full BFS layer at a time removes all nodes of the current depth simultaneously and decrements the indegrees of their strictly larger neighbors. When a neighbor's indegree drops to `0`, all strictly smaller paths feeding into it have finished, so it enters the next layer.
- **Key operations & costs:**
  - Computing initial indegrees: `O(mn)`
  - Queue enqueue / dequeue across the full traversal: `O(1)` per operation, `O(mn)` total
  - Total time: `O(mn)` · Total space: `O(mn)` (and completely avoids Python recursion-depth limits)
- **Python toolkit:**
```python
from collections import deque  # O(1) popleft() for level-by-level Kahn's BFS
from functools import cache    # Optional: memoizes top-down DFS(r, c) alternative
```
  - `deque` provides `O(1)` `append` and `popleft` (unlike `list.pop(0)`, which is `O(n)`).
  - Snapshot `len(ready)` at the start of each `while ready:` iteration (`for _ in range(len(ready)):`) to peel exactly one topological layer per round.
  - A tuple of 4 direction offsets `((-1, 0), (1, 0), (0, -1), (0, 1))` keeps orthogonal boundary checks concise.

---

## 2. Problem Reframing
- **In plain English:** Given an `m × n` grid of integers, find the maximum number of cells in a path where each step moves up, down, left, or right to a cell holding a strictly larger number. You may start and end at any cell.
- **Input → Output:** A 2D list `matrix` of non-negative integers (`1 <= m, n <= 200`) → an integer `>= 1` equal to the number of cells in the longest strictly increasing orthogonal path.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "strictly increasing path" | Strict inequality (`<`) enforces a global partial order → **no cycles possible** → the grid is a DAG. |
| Steps allowed in all 4 directions (`up, down, left, right`), starting anywhere | Standard row-by-row DP fails because dependencies go in all four directions; you must follow topological order (Kahn's BFS) or memoize DFS. |
| `1 <= m, n <= 200` (`m · n <= 40,000`) | Target `O(mn)` time and space. Note that a snake path can reach length `40,000`, which exceeds Python's default recursion limit (`1000`), making iterative Kahn's BFS especially clean and safe. |

**What this rules out:**
- **Row-by-row / column-by-column 2D DP:** Paths can snake upward or leftward, so `(r - 1, c)` and `(r, c - 1)` are not the only predecessors.
- **Greedy neighbor choice:** Stepping to the smallest (or largest) strictly greater neighbor can walk straight into a dead end.
- **Plain shortest-path BFS:** We want the *longest* path in a DAG, which requires waiting until *all* incoming predecessors finish (`indegree == 0`), not visiting a node on first contact.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Run plain DFS from every cell without memoization, or greedily move from each cell to its smallest strictly larger neighbor.
- **Counterexample / Bottleneck:**
  - **Greedy "pick smallest larger neighbor" fails** on:
    ```text
    [1, 2, 1]
    [3, 1, 1]
    [4, 5, 6]
    ```
    Starting at `(0, 0) = 1`, greedy steps to `2` (a dead end of length `2`), missing `1 → 3 → 4 → 5 → 6` (length `5`).
  - **Unmemoized DFS blows up exponentially (`O(2^(m + n))`):** On a simple grid where `matrix[r][c] = r + c`, every move right or down is strictly increasing. The same cells are recomputed along $\binom{m + n - 2}{m - 1}$ overlapping paths — astronomical for `200 × 200`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Direct every orthogonal edge from the smaller value to the larger value. In any DAG, the length of the longest path equals the **number of topological layers** peeled by Kahn's algorithm! Every cell is pushed into the queue only after its *longest* incoming chain has finished.
- **State / Invariant:**
  - `incoming[r][c]` = count of orthogonal neighbors `(nr, nc)` with `matrix[nr][nc] < matrix[r][c]` that have not yet been peeled.
  - **Layer invariant:** A cell enters the queue during round `k` (1-indexed) if and only if the longest strictly increasing path **ending at** `(r, c)` has length `k`.
- **Transition / Progression:**
  - Round 1 peels all cells with `incoming == 0` (local minima — longest ending path is `1`).
  - Peeling `(r, c)` decrements `incoming[nr][nc]` for every strictly larger neighbor `(nr, nc)`. The moment `incoming[nr][nc]` hits `0`, the last (and therefore deepest) predecessor of `(nr, nc)` just finished in the current round `k`, so `(nr, nc)` belongs to round `k + 1`.
  - *(Equivalent top-down view: `dfs(r, c) = 1 + max(dfs(nr, nc))` over strictly larger neighbors, cached per cell.)*

---

## 6. Visual Dry Run
Example 1: `matrix = [[9, 9, 4], [6, 6, 8], [2, 1, 1]]`.

```text
Grid values:          Initial incoming[r][c] (# strictly smaller neighbors):
  9  9  4               1  2  0     <-- (0,2)=4 has no smaller neighbor
  6  6  8               1  1  3
  2  1  1               1  0  0     <-- (2,1)=1 and (2,2)=1 have no smaller neighbor

Initial queue (indegree 0): [(0,2), (2,1), (2,2)]

Round 1: pop (0,2)=4, (2,1)=1, (2,2)=1
  - (0,2)=4 decrements (0,1): 2->1, (1,2): 3->2
  - (2,1)=1 decrements (1,1): 1->0 [enqueue], (2,0): 1->0 [enqueue]
  - (2,2)=1 decrements (1,2): 2->1
  Next queue: [(1,1), (2,0)]

Round 2: pop (1,1)=6, (2,0)=2
  - (1,1)=6 decrements (0,1): 1->0 [enqueue], (1,2): 1->0 [enqueue]
  - (2,0)=2 decrements (1,0): 1->0 [enqueue]
  Next queue: [(0,1), (1,2), (1,0)]

Round 3: pop (0,1)=9, (1,2)=8, (1,0)=6
  - (0,1)=9 and (1,2)=8 have no strictly larger neighbors
  - (1,0)=6 decrements (0,0): 1->0 [enqueue]
  Next queue: [(0,0)]

Round 4: pop (0,0)=9
  - no strictly larger neighbors -> Next queue: []

Queue empty -> return rounds = 4   (matches 1 -> 2 -> 6 -> 9)
```

---

## 7. Implementation Blueprint
1. **Initialize:** Record `rows`, `cols`, the 4 orthogonal `directions`, a `rows × cols` zero grid `incoming`, and an empty `deque` called `ready`.
2. **Build indegrees:** For every cell `(r, c)`, count how many in-bounds orthogonal neighbors have `matrix[nr][nc] < matrix[r][c]` and store that in `incoming[r][c]`. If `incoming[r][c] == 0`, append `(r, c)` to `ready`.
3. **Peel topological layers:** Set `rounds = 0`. While `ready` is non-empty:
   - Increment `rounds`.
   - Loop `len(ready)` times, popping `(r, c)` from the left.
   - For each in-bounds orthogonal neighbor `(nr, nc)` with `matrix[nr][nc] > matrix[r][c]`, decrement `incoming[nr][nc]`; if it reaches `0`, append `(nr, nc)` to `ready`.
4. **Finalize:** Return `rounds`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `1 × 1` grid (e.g. `[[1]]`): single cell has `incoming == 0`, peeled in 1 round → returns `1`.
  - All equal values (e.g. `[[5, 5], [5, 5]]`): no strictly smaller/larger edges exist, every cell has `incoming == 0`, all peeled together in Round 1 → returns `1`.
  - Strictly increasing snake across `200 × 200`: path length can be `40,000`, which crashes unguarded recursive DFS in Python (`RecursionError` around depth `1000`) unless you raise `sys.setrecursionlimit` or use Kahn's iterative BFS.
- **Implementation traps:**
  - **Strict vs. non-strict inequality:** Using `<=` or `>=` creates 2-cycles between equal adjacent cells; equal cells never get peeled in Kahn's algorithm (leaving nodes stuck with nonzero indegree) and cause infinite recursion in DFS.
  - **Direction mismatch:** `incoming[r][c]` counts **strictly smaller** neighbors (`<`), while relaxation during BFS pushes updates to **strictly larger** neighbors (`>`). Reversing either sign breaks the DAG orientation.
  - **Not snapshotting layer size:** Failing to loop over `range(len(ready))` mixes layers together and counts nodes instead of path length.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `207. Course Schedule` | `run 207` | Uses the exact same Kahn's indegree-peeling algorithm, but on an explicit prerequisite graph to detect cycles rather than measure longest depth. |
| `210. Course Schedule II` | `run 210` | Runs Kahn's topological sort to record the node order instead of counting peeled layers. |
| `994. Rotting Oranges` | `run 994` | Multi-source level-by-level grid BFS where the number of BFS rounds gives the answer, without indegree waiting. |
| `300. Longest Increasing Subsequence` | `run 300` | 1D sequence counterpart of finding the longest strictly increasing chain. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is the grid guaranteed to form a DAG even though paths can move in all four orthogonal directions?
2. In Kahn's algorithm, what does `incoming[r][c]` count, and why does a cell enter the queue only on the round equal to its longest ending path?
3. Why can iterative Kahn's BFS be safer than top-down memoized DFS on a `200 × 200` matrix in Python?

</details>
