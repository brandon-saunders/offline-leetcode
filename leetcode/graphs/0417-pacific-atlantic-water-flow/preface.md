# Preface: 417. Pacific Atlantic Water Flow

> **Topic:** `graphs` · **Difficulty:** Medium · **Core Pattern:** Reverse Multi-Source DFS (Border Reachability + Set Intersection)

---

## 1. Prerequisites & Core Concepts
### Reverse-Graph Reachability on a Grid
- **What it is:** Instead of asking "from every cell `(r, c)`, can water flow downhill to the Pacific border and to the Atlantic border?", reverse every directed edge and ask "starting from each ocean's border, which cells can we climb **uphill** to?"
- **How it works:** Water flows from `A -> B` iff `heights[A] >= heights[B]`. Reversing that relation, a cell `A` can drain into an ocean iff you can walk from that ocean's boundary to `A` by always stepping to neighbors with `heights[next] >= heights[curr]`. Running two linear traversals (one per ocean) and intersecting their visited sets solves every cell at once.
- **Key operations & costs:**
  - Two multi-source iterative DFS passes (one seeded with Pacific borders, one with Atlantic borders): `O(m · n)` time each, since each cell enters `seen` at most once per ocean and checks `4` orthogonal neighbors.
  - Set intersection over `m · n` grid coordinates: `O(m · n)` time.
  - Auxiliary space for `seen` sets and traversal stacks: `O(m · n)`.
- **Python toolkit:**
  - Only Python built-ins are needed (`set`, `list`, `tuple`). No standard-library imports are required.
  - Store grid coordinates as immutable `(r, c)` tuples so they can be hashed in a `set` (`seen = set(starts)`), and initialize the iterative DFS stack as `list(seen)` (which also deduplicates shared corners like `(0, 0)` and `(m - 1, n - 1)` automatically!).
  - Use the constant direction tuple `((1, 0), (-1, 0), (0, 1), (0, -1))` for 4-neighbor iteration.

---

## 2. Problem Reframing
- **In plain English:** You have an `m × n` elevation matrix bordered by the Pacific Ocean on the top and left edges, and the Atlantic Ocean on the bottom and right edges. Water moves 4-directionally to equal or lower heights and drains off any matching border edge; find all coordinates that have a valid downhill path to **both** oceans.
- **Input → Output:** Given `heights: list[list[int]]` (`m × n`), return a `list[list[int]]` of all `[r, c]` pairs (in any order) that can reach both the Pacific and Atlantic oceans.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "can reach **both** oceans" (two fixed target boundaries) | Decompose into two independent reachability queries (`can_reach_pacific` ∩ `can_reach_atlantic`). |
| Many candidate starting cells (`m · n`), few fixed destination sets (2 borders) | **Reverse the search direction**: multi-source DFS/BFS starting from the two ocean borders instead of from every interior cell. |
| "equal or lower elevation" (`<=` downhill, so `>=` uphill) | Equal-height plateaus create bidirectional edges (cycles!), so a `seen` visited set is mandatory to prevent infinite loops. |
| `1 <= m, n <= 200` (`m · n <= 40,000`) | Forward DFS from every cell is `O((m · n)²)` (`~1.6 × 10⁹` ops — too slow on flat plateaus), whereas reverse DFS from the 2 borders is `O(m · n)` (`~8 × 10⁴` ops). |

**What this rules out:**
- **Top-down Memoization / DP on the grid:** Because water can flow between **equal**-height neighbors (`heights[u] == heights[v]`), the flow graph is **not** a DAG — memoized recursion gets trapped in plateau cycles or prematurely caches `False` for cells currently on the recursion stack.
- **Shortest-Path / Dijkstra:** Only boolean reachability matters, not path length or minimum climb.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:**
  1. From every cell `(r, c)`, run a downhill DFS/BFS to see if it touches both borders (`O((m · n)²)`), **or**
  2. Try to cache per-cell reachability with `@lru_cache` during a forward downhill DFS.
- **Counterexample / Bottleneck:**
  - **All-equal plateau blowup (forward DFS):** On a `200 × 200` grid where every cell has height `1` except a barrier around one border, a forward search from every cell traverses up to `40,000` cells per start, doing `~1.6 × 10⁹` steps (`O((m · n)²)`).
  - **Forward memoization bug on plateaus:** Consider a 1-row grid `heights = [[2, 2, 1]]` (Pacific is left/top, Atlantic is right/bottom; imagine a corridor where only the right end exits to Atlantic). If forward DFS starts at `(0, 0)`, moves to `(0, 1)`, and `(0, 1)` tries `(0, 0)` (on stack -> skipped), it still succeeds here, **but** in a 2-cell plateau `A <-> B` where `A` is currently being explored and `B` queries `A`, caching `B = False` before `A` finishes exploring its other outgoing edges permanently corrupts `B`'s cached answer!
  - **Strict `>` instead of `>=`:** On `heights = [[1, 1], [1, 1]]`, water *can* flow across equal elevations, so every cell reaches both oceans; using `>` fails to cross flat plateaus.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** A cell `(r, c)` has a downhill path to the Pacific if and only if the Pacific border has an **uphill** (non-decreasing height) path to `(r, c)`. Reversing the arrows turns `m · n` redundant searches into just **two** multi-source traversals — one from the Pacific coastline and one from the Atlantic coastline.
- **State / Invariant:**
  - `pacific` is the exact set of coordinates reachable by starting on row `0` or column `0` and taking only steps where `heights[nr][nc] >= heights[row][col]`.
  - `atlantic` is the exact set of coordinates reachable by starting on row `m - 1` or column `n - 1` and taking only steps where `heights[nr][nc] >= heights[row][col]`.
  - A coordinate `(r, c)` can drain to both oceans **if and only if** `(r, c) in pacific and (r, c) in atlantic`.
- **Transition / Progression:** For each ocean, seed `seen` and `stack` with all border cells touching that ocean. Pop `(row, col)` and push any in-bounds, unseen neighbor `(nr, nc)` with `heights[nr][nc] >= heights[row][col]`, marking it in `seen` immediately. Because each cell is added to `seen` at most once per ocean, equal-height plateaus are crossed cleanly without ever cycling.

---

## 6. Visual Dry Run
Trace on **Example 1**:

```text
heights (5 x 5):
      c=0 c=1 c=2 c=3 c=4
  r=0:  1   2   2   3   5     <- Pacific border: top row (r=0) & left col (c=0)
  r=1:  3   2   3   4   4
  r=2:  2   4   5   3   1     <- Atlantic border: bottom row (r=4) & right col (c=4)
  r=3:  6   7   1   4   5
  r=4:  5   1   1   2   4

1) Uphill DFS from Pacific border (step to neighbor >= current):
   Notable climbs:
   - (0,1)=2 -> (1,1)=2 -> (2,1)=4 -> (2,2)=5 & (3,1)=7
   - (0,2)=2 -> (1,2)=3 -> (1,3)=4 -> (1,4)=4
   - Blocked at (2,3)=3: neighbors in P are (1,3)=4 and (2,2)=5, both > 3 (cannot climb down!)

2) Uphill DFS from Atlantic border (step to neighbor >= current):
   Notable climbs:
   - (4,0)=5 -> (3,0)=6 -> (3,1)=7
   - (4,2)=1 -> (3,2)=1 -> (2,2)=5 & (3,3)=4
   - (2,4)=1 -> (2,3)=3 -> (1,3)=4

   Pacific (P)          Atlantic (A)         Both (P & A)
   P P P P P            . . . . A            . . . . X   (0,4)
   P P P P P            . . . A A            . . . X X   (1,3), (1,4)
   P P P . .            . . A A A            . . X . .   (2,2)
   P P . . .            A A A A A            X X . . .   (3,0), (3,1)
   P . . . .            A A A A A            X . . . .   (4,0)

Intersection: [[0,4], [1,3], [1,4], [2,2], [3,0], [3,1], [4,0]]
```

Key decision at `(2, 3) = 3`: Atlantic climbs into it from `(2, 4) = 1` (`3 >= 1`) and continues up to `(1, 3) = 4`, whereas Pacific can never enter `(2, 3)` because all adjacent Pacific-reachable cells (`(1, 3) = 4`, `(2, 2) = 5`) are strictly higher (`3 < 4` and `3 < 5`).

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Capture `rows = len(heights)` and `cols = len(heights[0])`.
   - Define a helper `reachable(starts)` that initializes `seen = set(starts)` and `stack = list(seen)`.
2. **Main loop (inside `reachable`):**
   - While `stack` is non-empty, pop `(row, col)` from `stack`.
3. **Update / Transition:**
   - For each of the 4 orthogonal neighbors `(nr, nc)` of `(row, col)`:
     - Check that `(nr, nc)` is in bounds, not in `seen`, and `heights[nr][nc] >= heights[row][col]` (uphill or equal).
     - If all hold, add `(nr, nc)` to `seen` and push `(nr, nc)` onto `stack`.
   - Return `seen`.
4. **Finalize:**
   - Call `pacific = reachable(top row + left col)` and `atlantic = reachable(bottom row + right col)`.
   - Collect and return all `[r, c]` where `(r, c)` is present in both `pacific` and `atlantic`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `1 × 1` grid (Example 2, `[[1]]`): `(0, 0)` is on *both* ocean borders, so it is seeded into both `pacific` and `atlantic` and returned as `[[0, 0]]`.
  - `1 × n` or `m × 1` single-strip grid: Every cell touches both borders simultaneously, so every cell is returned regardless of elevation differences!
  - Flat plateau (all equal heights): Every cell can reach every other cell via `>=`, so all `m · n` coordinates are returned in `O(m · n)` time.
- **Implementation traps:**
  - **Forgetting `=` in the height comparison:** Using `>` instead of `>=` breaks equal-height water flow (for example, `(1, 3) = 4 -> (1, 4) = 4` in Example 1).
  - **Reversing the inequality direction:** Comparing `heights[nr][nc] <= heights[row][col]` when walking *from* the oceans computes downhill flow *away* from the oceans — the exact opposite of what we want!
  - **Duplicate corner seeds:** Top-left `(0, 0)` appears in both the top row and left column (and `(m - 1, n - 1)` in bottom row and right column); building `stack = list(set(starts))` deduplicates them cleanly.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `130. Surrounded Regions` | `run 130` | Uses the exact same border-seeded reverse-reachability trick: flood-fill inward from boundary `'O'` cells instead of testing every interior region. |
| `286. Walls and Gates` | Not in repo | Also flips the search direction from destinations (gates) outward to drop `O((m · n)²)` per-cell searches down to `O(m · n)`. |
| `200. Number of Islands` | `run 200` | Shares the 4-directional grid DFS/BFS traversal pattern, without elevation monotonicity or dual-set intersection. |
| `329. Longest Increasing Path in a Matrix` | `run 329` | Also traverses a 2D height grid along monotonic neighbor transitions, but requires strict increase (`>`), forming a DAG where memoized DFS works. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why do we check `heights[nr][nc] >= heights[row][col]` (uphill) when water actually flows downhill (`<=`)?
2. Why does top-down memoization from each cell fail on this problem even though it works on `329. Longest Increasing Path in a Matrix`?
3. What are the exact border coordinates used to seed the Pacific search and the Atlantic search?

</details>
