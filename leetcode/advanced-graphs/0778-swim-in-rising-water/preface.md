# Preface: 778. Swim in Rising Water

> **Topic:** `advanced-graphs` · **Difficulty:** Hard · **Core Pattern:** Modified Dijkstra's Algorithm (Minimax / Bottleneck Path)

---

## 1. Prerequisites & Core Concepts

### Modified Dijkstra (Minimax / Bottleneck Shortest Path)
- **What it is:** A generalization of Dijkstra's algorithm where the cost of a path is not the **sum** of its weights, but the **maximum** weight encountered along the path (the path's bottleneck). We want the path from start to finish that **minimizes this maximum**.
- **How it works:** Standard Dijkstra works for any path-cost function that is **monotonically non-decreasing** as edges are appended. Since `max(path_cost, next_elevation) >= path_cost`, extending a path can never lower its required water level! Therefore, popping the cell `(time, r, c)` with the smallest required water level from a min-heap permanently settles that cell's optimal bottleneck level, allowing us to stop the instant `(n - 1, n - 1)` is popped.
- **Key operations & costs:**
  - Grid has `V = n²` cells and `E <= 4n²` 4-directional neighbor transitions.
  - Each heap push/pop (`heappush`, `heappop`): `O(log n²) = O(log n)` time.
  - Relaxing neighbors across the grid: `O(n² log n)` total time, `O(n²)` space for `best` grid and heap.
- **Python toolkit:**
```python
from heapq import heappop, heappush
```
  - Store heap entries as `(required_time, r, c)` so Python's min-heap always pops the cell with the smallest required water level first.
  - Initialize the 2D `best` table with a list comprehension `[[float("inf")] * n for _ in range(n)]` — never `[[float("inf")] * n] * n`, which aliases every row to the same list!
  - Iterate 4-directional neighbors cleanly with `for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):` and bounds check `0 <= nr < n and 0 <= nc < n`.

---

## 2. Problem Reframing
- **In plain English:** Because swimming between adjacent submerged cells takes zero time, you can traverse a path from `(0, 0)` to `(n - 1, n - 1)` at time `t` if and only if **every** cell along that path has elevation `<= t`. Thus the earliest arrival time is the minimum possible **maximum elevation** over all 4-directional paths from `(0, 0)` to `(n - 1, n - 1)`.
- **Input → Output:** An `n × n` integer grid of distinct elevations (`0` through `n² - 1`) → a single integer, the smallest water level `t` for which a valid 4-directional path connects `(0, 0)` to `(n - 1, n - 1)`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "at time `t`, cells with elevation at most `t` can be occupied; swimming takes no time" | Path cost = `max(elevation on path)`, not sum of elevations → **Minimax / Bottleneck path**. |
| "earliest time you can reach `(n - 1, n - 1)`" | Minimize the bottleneck across all paths → **Modified Dijkstra** with `candidate = max(time, grid[nr][nc])` (or Binary Search + BFS). |
| `1 <= n <= 50`, `0 <= grid[r][c] < n²` | `n² <= 2,500` cells: `O(n² log n)` Modified Dijkstra runs in a few thousand heap ops; `O(n⁴)` linear scanning of levels is needlessly slow (`6.25 × 10⁶`). |
| "horizontally or vertically adjacent cells" | Movement goes in **all 4 directions** (up, down, left, right), forming an undirected grid graph with cycles. |

**What this rules out:**
- **Top-down / Bottom-up Grid DP (moving only right & down):** Paths can snake left and up around high-elevation walls, so the grid is **not** a DAG.
- **Unweighted BFS:** Finds fewest steps, not smallest peak elevation; a longer detour through low elevations beats a short path over a high cell.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct 1 (2D Grid DP assuming only right/down moves):** Compute `dp[r][c] = max(grid[r][c], min(dp[r-1][c], dp[r][c-1]))`.
  - **Counterexample (Example 2):**
    ```text
     0  1  2  3  4
    24 23 22 21  5
    12 13 14 15 16
    11 17 18 19 20
    10  9  8  7  6
    ```
    Any path restricted to moving only right and down must either step into `{24, 23, 22, 21}` or go `0->1->2->3->4->5->16->20->6`, giving a bottleneck of at least **`20`**. The true optimal path snakes **left** along row 2 (`16 -> 15 -> 14 -> 13 -> 12`), down column 0 (`11 -> 10`), and right along row 4 (`9 -> 8 -> 7 -> 6`), achieving bottleneck **`16`**.
- **First instinct 2 (Linearly testing every water level `t = 0, 1, ..., n² - 1` with BFS):**
  - **Bottleneck:** Runs up to `O(n²)` separate `O(n²)` BFS traversals → `O(n⁴)` time. Both Modified Dijkstra and Binary Search + BFS improve this to `O(n² log n)`, with Modified Dijkstra solving it in a single pass with early exit.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Imagine the water level rising slowly from `grid[0][0]`, expanding your reachable flooded region one lowest-elevation boundary cell at a time. That greedy frontier expansion is *literally* Dijkstra's algorithm where the relaxation rule replaces addition (`dist + w`) with `max(time, grid[nr][nc])`. Because taking `max` can never shrink a path's cost, the first non-stale pop of `(n - 1, n - 1)` is guaranteed to be the global minimum time.
- **State / Invariant:**
  - `best[r][c]` stores the smallest known water level required to reach `(r, c)` from `(0, 0)` (`inf` if undiscovered).
  - Every cell popped from the min-heap with `time == best[r][c]` has its final, optimal arrival time settled.
  - Because every unpopped entry in `heap` has required water level `>= time`, no unexplored detour can reach `(r, c)` with a lower peak elevation.
- **Transition / Progression:** Pop `(time, r, c)` with minimal `time`. Discard if `time != best[r][c]`. If `(r, c) == (n - 1, n - 1)`, return `time` immediately. Otherwise, for each in-bounds 4-neighbor `(nr, nc)`, compute `candidate = max(time, grid[nr][nc])`; if `candidate < best[nr][nc]`, update `best[nr][nc]` and push `(candidate, nr, nc)`.

---

## 6. Visual Dry Run
Tracing **Example 1:** `grid = [[0, 2], [1, 3]]` (`n = 2`, start `(0, 0)`, target `(1, 1)`)

```text
Grid:
  (0,0)=0   (0,1)=2
  (1,0)=1   (1,1)=3
```

| Step | Popped `(time, r, c)` | Key Decision / Relaxations | `best` Grid | Min-Heap (after) |
| --- | --- | --- | --- | --- |
| Init | — | Start cell requires `grid[0][0] = 0` | `[[0, inf], [inf, inf]]` | `[(0, 0, 0)]` |
| 1 | `(0, 0, 0)` | `(1,0): max(0,1)=1`; `(0,1): max(0,2)=2` | `[[0, 2], [1, inf]]` | `[(1, 1, 0), (2, 0, 1)]` |
| 2 | `(1, 1, 0)` | **Pops lowest frontier `1` first.** `(1,1): max(1,3)=3` | `[[0, 2], [1, 3]]` | `[(2, 0, 1), (3, 1, 1)]` |
| 3 | `(2, 0, 1)` | `(1,1): max(2,3)=3` — not `< best[1][1]=3`, skip | `[[0, 2], [1, 3]]` | `[(3, 1, 1)]` |
| 4 | `(3, 1, 1)` | Reached target `(1, 1)` → **return `3`** | `[[0, 2], [1, 3]]` | `[]` |

---

## 7. Implementation Blueprint
1. **Initialize:** Set `n = len(grid)`. Allocate an `n × n` grid `best` filled with `float("inf")`, set `best[0][0] = grid[0][0]`, and initialize `heap = [(grid[0][0], 0, 0)]`.
2. **Main Loop:** While `heap` is non-empty, pop `(time, r, c)` using `heappop(heap)`.
   - Skip stale entries where `time != best[r][c]`.
   - **Early exit:** If `(r, c) == (n - 1, n - 1)`, return `time`.
3. **Update / Transition:** For each of the 4 orthogonal neighbors `(nr, nc)` within `[0, n - 1]`:
   - Compute `candidate = max(time, grid[nr][nc])`.
   - If `candidate < best[nr][nc]`, update `best[nr][nc] = candidate` and push `(candidate, nr, nc)` onto `heap`.
4. **Finalize:** Since the full grid is always connected, the early exit inside the loop always returns the answer. *(Note: Binary Search over `[max(grid[0][0], grid[n-1][n-1]), n² - 1]` paired with BFS reachability also achieves `O(n² log n)`.)*

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `n == 1` (e.g., `grid = [[0]]`): `(0, 0)` is both start and finish; initializing `best[0][0] = grid[0][0]` immediately pops and returns `grid[0][0]`.
  - High starting cell (e.g., `grid[0][0] > 0` in a `2 × 2` like `[[3, 1], [2, 0]]`): you cannot even *occupy* `(0, 0)` until `t = grid[0][0]`, so seeding with `0` instead of `grid[0][0]` is a bug!
- **Implementation traps:**
  - **Row aliasing in `best`:** Writing `[[float("inf")] * n] * n` makes every row share the exact same list object, corrupting updates across rows.
  - **Adding instead of taking `max`:** Writing `time + grid[nr][nc]` solves minimum path sum instead of minimum water level.
  - **Forgetting stale-entry skip or visited tracking:** Without `time != best[r][c]` (or a `visited` set), cells can be re-expanded redundantly.
  - **Assuming `grid[0][0]` is always `0`:** The constraints only say `0 <= grid[r][c] < n²` and all elevations are distinct; `grid[0][0]` does not have to be `0`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `1631. Path With Minimum Effort` | Not in repo | Same minimax Dijkstra pattern on a 2D grid, minimizing the max absolute *difference* between adjacent cells rather than max cell elevation. |
| `743. Network Delay Time` | `run 743` | Classic additive Dijkstra (`elapsed + w`) on a general graph, contrasting directly with minimax relaxation (`max(time, grid[nr][nc])`). |
| `1091. Shortest Path in Binary Matrix` | Not in repo | Unweighted grid shortest path where plain BFS suffices instead of a min-heap. |
| `1584. Min Cost to Connect All Points` | `run 1584` | Prim's MST expands the lowest-cost frontier with a min-heap — closely linked because the minimax path between two nodes always lies on the graph's MST. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does standard 2D DP (moving only right and down) fail on this grid problem, and what property of `max(time, grid[nr][nc])` makes Dijkstra's greedy settlement valid?
2. Why must the min-heap start with `(grid[0][0], 0, 0)` instead of `(0, 0, 0)`?
3. What alternative `O(n² log n)` algorithm solves this problem without a priority queue, and what monotonic property does it exploit?

</details>
