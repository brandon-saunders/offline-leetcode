# Preface: 743. Network Delay Time

> **Topic:** `advanced-graphs` · **Difficulty:** Medium · **Core Pattern:** Dijkstra's Shortest Path (Min-Heap)

---

## 1. Prerequisites & Core Concepts

### Dijkstra's Algorithm (Single-Source Shortest Path with Nonnegative Weights)
- **What it is:** A greedy shortest-path algorithm that computes the minimum distance from one source vertex `k` to every reachable vertex in a directed or undirected graph whose edge weights are all `>= 0`.
- **How it works:** Maintain a `distance` table holding the best known arrival time to each node (initialized to `inf`, with `distance[k] = 0`) and a **min-heap** (priority queue) of `(elapsed_time, node)` candidates. Repeatedly pop the candidate with the smallest `elapsed_time`. Because no edge has negative weight, no future path through unvisited nodes can ever arrive earlier than the current minimum heap entry — so the first non-stale pop of any node `u` permanently settles `u`'s exact shortest-path time. Relaxing `u`'s outgoing edges updates neighbors whenever `elapsed + w < distance[v]`.
- **Key operations & costs:**
  - Build adjacency list for `V = n` nodes and `E = len(times)` edges: `O(V + E)` time, `O(V + E)` space.
  - Heap push (`heappush`) / pop (`heappop`): `O(log E)` per operation, at most `E` pushes total.
  - Stale-entry skip (lazy deletion): `O(1)` comparison `elapsed != distance[u]`.
  - Total complexity: `O(V + E log E)` time (equivalently `O(V + E log V)`), `O(V + E)` space.
- **Python toolkit:**
```python
from heapq import heappop, heappush
```
  - Python's `heapq` implements a **min-heap** on a plain `list`; storing tuples as `(elapsed_time, node)` orders entries by `elapsed_time` first.
  - `heapq` has no `decrease-key` operation, so use **lazy deletion**: push the improved `(candidate, v)` tuple onto the heap and skip outdated entries upon pop when `elapsed != distance[u]`.
  - Use `float("inf")` as the unreachable sentinel and allocate `[[] for _ in range(n + 1)]` / `[float("inf")] * (n + 1)` to accommodate 1-indexed node labels `1..n`.

---

## 2. Problem Reframing
- **In plain English:** A signal leaves node `k` at time `0` and travels simultaneously along directed edges with nonnegative travel times. Find the time when the *last* node receives the signal — which is simply the **maximum** of the shortest-path arrival times from `k` to all nodes `1..n`.
- **Input → Output:** Directed weighted edges `times` (`[u, v, w]`), node count `n`, source `k` → an integer representing `max(shortest_time(k -> v) for v in 1..n)`, or `-1` if at least one node is unreachable from `k`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "earliest time at which every node has received it", signal starts at one node `k` | Single-source shortest paths to **all** vertices; answer is the maximum shortest distance. |
| `0 <= w <= 100` (all weights nonnegative) | **Dijkstra's algorithm** is valid and optimal because nonnegative weights guarantee greedy settlement. |
| `1 <= k <= n <= 100`, `1 <= len(times) <= 6000`, no parallel `(u, v)` | Dense-ish small graph (`E <= 6000`); `O(V + E log E)` Dijkstra runs in microseconds (Bellman-Ford `O(V · E)` also passes, though slower). |
| "If some node cannot receive it, return `-1`" | Check whether any node `1..n` remains at `inf` after Dijkstra completes. |

**What this rules out:**
- **Plain unweighted BFS:** Treats every hop as unit cost `1`, failing immediately whenever a multi-hop path has smaller total weight than a direct edge.
- **Topological sort DP:** The directed graph can contain cycles, so no topological ordering exists in general.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (Unweighted BFS marking nodes visited on discovery):** Run a FIFO queue from `k` and record arrival time the first time each node is reached.
  - **Counterexample:** `n = 3, k = 1, times = [[1, 2, 10], [1, 3, 1], [3, 2, 2]]`.
  - BFS visits `2` directly in 1 hop with time `10` and marks `2` as visited. It never updates `2` via the 2-hop route `1 -> 3 -> 2` whose true arrival time is `1 + 2 = 3`.
  - Plain BFS returns `10` instead of the true answer `3`.
- **Second trap (Dijkstra without lazy deletion or skipping on push):** Marking a node `visited` at **push** time instead of **pop** time breaks on the exact same counterexample (`(10, 2)` gets pushed before `(3, 2)` is discovered).

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Because the signal propagates along all outgoing edges in parallel, every node `v` first receives the signal along the **shortest weighted path** from `k` to `v`. The entire network is informed once the slowest of those shortest paths finishes. Expanding nodes in non-decreasing order of arrival time via a min-heap ensures the first time we pop `u` (matching `distance[u]`), its arrival time can never be improved later.
- **State / Invariant:**
  - `distance[v]` stores the shortest arrival time from `k` to `v` discovered *so far* (`inf` if unseen).
  - Every settled node `u` (popped with `elapsed == distance[u]`) already has its final, globally optimal shortest-path time.
  - Any heap entry with `elapsed > distance[u]` is **stale** (superseded by a shorter path found after it was pushed) and must be discarded immediately.
- **Transition / Progression:** Pop `(elapsed, u)` with minimum `elapsed`. If `elapsed != distance[u]`, skip it. Otherwise, for each outgoing edge `(v, w)`, compute `candidate = elapsed + w`; if `candidate < distance[v]`, update `distance[v] = candidate` and push `(candidate, v)` into the min-heap. When the heap empties, every reachable node has its exact shortest time in `distance[1:]`.

---

## 6. Visual Dry Run
Tracing **Example 1:** `times = [[2, 1, 1], [2, 3, 1], [3, 4, 1]]`, `n = 4`, `k = 2`

```text
Adjacency list (1-indexed):
  1: []
  2: [(1, 1), (3, 1)]
  3: [(4, 1)]
  4: []
```

| Step | Popped `(elapsed, u)` | Stale? | Relaxations | `distance[1..4]` | Min-Heap (after) |
| --- | --- | --- | --- | --- | --- |
| Init | — | — | `distance[2] = 0` | `[inf, 0, inf, inf]` | `[(0, 2)]` |
| 1 | `(0, 2)` | No | `1 -> 0+1=1`, `3 -> 0+1=1` | `[1, 0, 1, inf]` | `[(1, 1), (1, 3)]` |
| 2 | `(1, 1)` | No | none | `[1, 0, 1, inf]` | `[(1, 3)]` |
| 3 | `(1, 3)` | No | `4 -> 1+1=2` | `[1, 0, 1, 2]` | `[(2, 4)]` |
| 4 | `(2, 4)` | No | none | `[1, 0, 1, 2]` | `[]` |

**Finalize:** `max(distance[1:]) = max(1, 0, 1, 2) = 2` (all finite) → return `2`.
*(Key decision on denser graphs: if a better path to node `v` is found while an older `(old_t, v)` still sits in the heap, updating `distance[v]` and skipping `elapsed != distance[u]` on pop prevents redundant re-expansion.)*

---

## 7. Implementation Blueprint
1. **Initialize:** Build an adjacency list `outgoing` of size `n + 1` where `outgoing[u]` stores `(v, w)` pairs. Create `distance = [float("inf")] * (n + 1)` with `distance[k] = 0`, and initialize `heap = [(0, k)]`.
2. **Main Loop:** While `heap` is non-empty, pop `(elapsed, u)` with `heappop(heap)`.
   - **Skip stale entries:** If `elapsed != distance[u]`, `continue`.
3. **Update / Transition:** For every neighbor `(v, w)` in `outgoing[u]`, compute `candidate = elapsed + w`. If `candidate < distance[v]`, set `distance[v] = candidate` and push `(candidate, v)` with `heappush`.
4. **Finalize:** Compute `result = max(distance[1:])` (ignoring unused index `0`). If `result == float("inf")`, return `-1`; otherwise return `int(result)`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `n == 1, k == 1`: `distance[1] = 0`, loop runs once, returns `0`.
  - Zero-weight edges (`w == 0`): valid in Dijkstra since `w >= 0` preserves monotonicity; strict improvement check `<` prevents infinite looping on zero-weight cycles.
  - Disconnected node or reverse-only edge (Example 3: `[[1, 2, 1]], n = 2, k = 2`): `distance[1]` remains `inf`, must return `-1`.
- **Implementation traps:**
  - **1-indexed vs. 0-indexed slicing:** Taking `max(distance)` instead of `max(distance[1:])` includes unused `distance[0] = inf` and ALWAYS returns `-1`!
  - **Relaxing with `<=` instead of `<`:** On zero-weight cycles (`u -> v` weight `0`, `v -> u` weight `0`), `<=` causes an infinite loop. Always require strict improvement `candidate < distance[v]`.
  - **Storing `(node, elapsed)` in the heap:** Python compares tuples left-to-right, so the weight/time **must** be the first element `(elapsed, node)`.
  - **Returning early on the first target pop:** Unlike point-to-point shortest path, here you must settle *all* `n` nodes (or track a settled counter and exit only when `settled == n`).

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `787. Cheapest Flights Within K Stops` | `run 787` | Single-source shortest path with an extra hop limit, breaking plain Dijkstra's single-distance invariant and favoring bounded Bellman-Ford. |
| `1514. Path with Maximum Probability` | Not in repo | Same Dijkstra framework, but maximizes a product of probabilities (`<= 1`) using a max-heap (negated probabilities). |
| `1976. Number of Ways to Arrive at Destination` | Not in repo | Extends Dijkstra to count how many distinct shortest paths achieve `distance[v]` alongside tracking minimum travel time. |
| `1631. Path With Minimum Effort` | Not in repo | Minimax Dijkstra on a 2D grid, replacing additive relaxation `elapsed + w` with `max(effort, edge_cost)`. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does Dijkstra's algorithm guarantee that the first non-stale pop of node `u` has found `u`'s exact shortest-path time — and what edge property would break this guarantee?
2. Why is `if elapsed != distance[u]: continue` needed when using Python's `heapq`, and why must edge relaxation check `<` rather than `<=`?
3. What bug happens if you return `max(distance)` instead of `max(distance[1:])` on a 1-indexed `distance` array of length `n + 1`?

</details>
