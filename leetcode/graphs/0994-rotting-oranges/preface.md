# Preface: 994. Rotting Oranges

> **Topic:** `graphs` · **Difficulty:** Medium · **Core Pattern:** Level-Order Multi-Source BFS

---

## 1. Prerequisites & Core Concepts
### Level-Order Multi-Source BFS
- **What it is:** A breadth-first search initialized with **all** starting sources simultaneously (minute `0`), where each full batch of currently queued nodes represents one simultaneous unit of elapsed time.
- **How it works:** All initially rotten oranges (`2`) begin spreading at the exact same instant. Snapshot `len(queue)` at the start of each outer loop iteration and pop exactly that many cells — every newly rotted fresh orange (`1`) is appended to the back of the queue for the *next* minute, cleanly separating wave `t` from wave `t + 1`.
- **Key operations & costs:**
  - Initial grid scan to seed sources and count fresh oranges: `O(m · n)`.
  - Queue `append` / `popleft`: `O(1)` per cell; each fresh orange transitions `1 → 2` at most once → `O(m · n)` total time and `O(m · n)` worst-case queue space.
- **Python toolkit:**
```python
from collections import deque
```
  - `deque` provides `O(1)` `popleft()` for FIFO level-order traversal.
  - Snapshot the current minute's frontier with `for _ in range(len(queue)):` — Python evaluates `len(queue)` once before the loop begins, so newly appended next-minute cells stay isolated for the next wave.

---

## 2. Problem Reframing
- **In plain English:** On a grid of empty cells (`0`), fresh oranges (`1`), and rotten oranges (`2`), rot spreads simultaneously each minute from every rotten orange to its 4 orthogonal fresh neighbors. Find the minimum number of minutes until zero fresh oranges remain, or `-1` if any fresh orange is unreachable.
- **Input → Output:** `grid: list[list[int]]` (`m × n`, values in `{0, 1, 2}`) → integer minimum elapsed minutes (`0` if there are no fresh oranges initially, `-1` if at least one fresh orange can never rot).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Each minute, every fresh orange sharing an edge with an already rotten orange becomes rotten. Changes during a minute happen simultaneously." | Simultaneous unit-step wave propagation from multiple starting points → level-order multi-source BFS. |
| "Return the fewest elapsed minutes after which no fresh orange remains" | Track a `fresh` counter; stop as soon as `fresh == 0` so you don't count an extra trailing minute after the last orange rots. |
| `1 <= m, n <= 10` (`m · n <= 100`) | Small grid makes even naive `O((m · n)²)` simulation passable, but `O(m · n)` multi-source BFS is the canonical optimal pattern for any grid size. |

**What this rules out:**
- **Single-source BFS / DFS:** Running DFS explores one deep chain to completion before starting from other rotten oranges, distorting the simultaneous minimum arrival time from the *nearest* rotten orange.
- **Dijkstra's algorithm:** Every orthogonal step takes exactly `1` minute (unweighted), so a FIFO `deque` already processes cells in exact chronological order without `O(log(mn))` heap overhead.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Simulate minute-by-minute by scanning the grid with nested loops and immediately flipping any fresh orange adjacent to a `2` into a `2` in-place (or running BFS without guarding `fresh > 0` in the loop condition).
- **Counterexample / Bottleneck:**
  1. **In-place cascading bug:** On `grid = [[2, 1, 1]]`:
     - Scanning left-to-right in minute 1 sees `(0, 1)` adjacent to `2` at `(0, 0)` and sets `grid[0][1] = 2`.
     - Immediately afterward in the *same* minute 1 scan, `(0, 2)` sees the newly written `2` at `(0, 1)` and also rots!
     - Result: `1` minute instead of the true answer `2`.
  2. **Extra-minute off-by-one bug in BFS:** If you loop `while queue:` (without `and fresh`) and increment `minutes += 1` after every layer, then after the last fresh orange rots in minute `4`, it is still sitting in `queue`. The loop runs a **5th** iteration just to pop it with zero neighbors and wrongly returns `5`!

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** The time at which any fresh orange rots is simply its shortest 4-directional grid distance to the **nearest** initially rotten orange (passing only through oranges). Seeding all initially rotten oranges into one BFS queue at minute `0` computes every orange's rotting minute in a single linear wave, and the answer is the maximum rotting minute over all fresh oranges.
- **State / Invariant:**
  - At the start of each `while queue and fresh:` iteration:
    - `minutes` equals the exact number of minutes elapsed so far.
    - `queue` holds *only* the frontier of oranges that became rotten at time `minutes` (not earlier, not later).
    - `fresh` equals the exact count of cells still holding `1` in `grid`.
    - Mutating `grid[nr][nc] = 2` *immediately upon enqueue* acts as an in-place visited marker so no fresh orange is ever enqueued or decremented twice.
- **Transition / Progression:**
  - Pop `len(queue)` cells for the current wave. For each 4-directional neighbor `(nr, nc)` that is in bounds and equals `1`, set `grid[nr][nc] = 2`, decrement `fresh -= 1`, and append `(nr, nc)` to `queue`.
  - After the layer finishes, increment `minutes += 1`. Whenever all fresh oranges are reachable, every entered wave is guaranteed to rot at least one fresh orange and the loop exits the instant `fresh` hits `0`, so `minutes` is exact. If an isolated fresh orange exists, any trailing empty wave drains `queue` and leaves `fresh > 0`, which still correctly returns `-1`.

---

## 6. Visual Dry Run
Input (Example 1): `grid = [[2,1,1], [1,1,0], [0,1,1]]`

```text
Init scan:
  queue = [(0,0)], fresh = 6, minutes = 0

Minute 1 (layer size = 1):
  pop (0,0) -> rot (1,0) and (0,1)
  grid: [[2,2,1], [2,1,0], [0,1,1]]
  queue = [(1,0), (0,1)], fresh = 4, minutes = 1

Minute 2 (layer size = 2):
  pop (1,0) -> rot (1,1)
  pop (0,1) -> rot (0,2)  [(1,1) already 2, skipped!]
  grid: [[2,2,2], [2,2,0], [0,1,1]]
  queue = [(1,1), (0,2)], fresh = 2, minutes = 2

Minute 3 (layer size = 2):
  pop (1,1) -> rot (2,1)
  pop (0,2) -> no fresh neighbors
  grid: [[2,2,2], [2,2,0], [0,2,1]]
  queue = [(2,1)], fresh = 1, minutes = 3

Minute 4 (layer size = 1):
  pop (2,1) -> rot (2,2)
  grid: [[2,2,2], [2,2,0], [0,2,2]]
  queue = [(2,2)], fresh = 0, minutes = 4

Loop check `while queue and fresh`:
  fresh == 0 -> STOP immediately (do NOT process (2,2) as Minute 5!)

Final check: fresh == 0 -> return 4
```

*Key decision:* Guarding the loop with `while queue and fresh:` terminates right after Minute 4 even though `(2,2)` is still inside `queue`, preventing an off-by-one return of `5`.

---

## 7. Implementation Blueprint
1. **Initialize:** Create `queue = deque()`, `fresh = 0`, and `minutes = 0`.
2. **Initial grid scan:** Iterate through every `(r, c)` in `grid`:
   - If `grid[r][c] == 2`, append `(r, c)` to `queue`.
   - Else if `grid[r][c] == 1`, increment `fresh += 1`.
3. **Level-order multi-source BFS:**
   - Loop `while queue and fresh:`.
   - Iterate `for _ in range(len(queue)):`, popping `(r, c)` from the left.
   - Check the 4 orthogonal neighbors `(nr, nc)`: if in bounds and `grid[nr][nc] == 1`, mark `grid[nr][nc] = 2`, decrement `fresh -= 1`, and append `(nr, nc)` to `queue`.
   - After finishing the layer, increment `minutes += 1`.
4. **Finalize:** Return `minutes` if `fresh == 0`, otherwise return `-1`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - **Zero fresh oranges initially (Example 3: `[[0, 2]]`, or `[[0]]`):** `fresh == 0`, so the `while` loop never executes and returns `0` immediately (never `-1`!).
  - **Fresh oranges exist, zero rotten oranges (`[[1]]`):** `queue` is empty, loop never runs, `fresh == 1 > 0` → returns `-1`.
  - **Multiple disconnected rotten sources:** Seeding *all* `2`s before starting BFS guarantees the faster source wins naturally.
  - **Isolated fresh orange behind `0`s (Example 2):** `queue` empties while `fresh > 0` → returns `-1`.
- **Implementation traps:**
  - **Using `while queue:` instead of `while queue and fresh:`:** Causes an off-by-one error (`minutes + 1`) because the final newly rotted oranges sit in `queue` for one extra empty round.
  - **Marking `grid[nr][nc] = 2` on dequeue instead of enqueue:** If two rotten oranges in the same minute share a fresh neighbor (like `(1,1)` in Example 1, adjacent to both `(1,0)` and `(0,1)`), that neighbor gets enqueued twice and `fresh` gets double-decremented!
  - **Forgetting to snapshot `len(queue)` per minute:** Processing continuously without batching by layer loses track of when one minute ends and the next begins (unless you store `(r, c, minute)` tuples on every queue entry instead).

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `286. Walls and Gates` | Not in repo | Identical multi-source BFS seeded from all gates at distance `0`, writing each room's shortest distance into the grid instead of returning the max distance. |
| `542. 01 Matrix` | Not in repo | Same multi-source BFS wave from all `0` cells simultaneously, filling an output matrix of shortest distances to the nearest `0`. |
| `934. Shortest Bridge` | Not in repo | Combines DFS component discovery with this exact multi-source BFS wave expansion, stopping on the *first* target hit rather than waiting for all targets. |
| `1091. Shortest Path in Binary Matrix` | Not in repo | Single-source level-order BFS on a grid with 8-directional movement rather than 4-directional multi-source propagation. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does the loop condition `while queue and fresh:` prevent an off-by-one error in `minutes`, and what happens if an unreachable fresh orange causes a trailing empty wave?
2. What breaks if you mark `grid[nr][nc] = 2` when **popping** from the queue instead of when **pushing** into the queue?
3. What should the algorithm return for `grid = [[0]]` (no oranges at all) versus `grid = [[1]]` (one fresh orange, no rotten oranges)?

</details>
