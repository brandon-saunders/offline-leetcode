# Preface: 787. Cheapest Flights Within K Stops

> **Topic:** `advanced-graphs` · **Difficulty:** Medium · **Core Pattern:** Bounded Bellman-Ford (Dynamic Programming over Edge Count)

---

## 1. Prerequisites & Core Concepts

### Bounded Bellman-Ford (Shortest Paths Using at Most `m` Edges)
- **What it is:** Bellman-Ford computes shortest paths from a single source by relaxing **all edges** repeatedly in discrete rounds. Running Bellman-Ford for exactly `m` rounds (while reading only from the previous round's distances) computes the exact minimum cost from `src` to every node using **at most `m` edges**.
- **How it works:** Let `cost[v]` be the minimum price to reach city `v` after round `r - 1` (using at most `r - 1` flights). In round `r`, we snapshot `next_cost = cost.copy()` and try every directed flight `(u, v, price)`: if `cost[u] + price < next_cost[v]`, we update `next_cost[v]`. Reading strictly from `cost[u]` and writing strictly to `next_cost[v]` enforces a hard **one-flight-per-round** boundary — making Bellman-Ford identical to space-optimized 2D DP `dp[r][v] = min(dp[r-1][v], min_{u->v}(dp[r-1][u] + price))`.
- **Key operations & costs:**
  - Initialize `cost` array of length `V = n`: `O(V)` time, `O(V)` space.
  - Per round (`k + 1` rounds total): copy `cost` (`O(V)`) + scan all `E = len(flights)` edges (`O(E)`).
  - Total complexity: `O((k + 1) · (V + E))` time, `O(V)` auxiliary space (no adjacency list needed!).
- **Python toolkit:**
  - Uses Python built-ins only (`list`, `float("inf")`) — no stdlib imports required.
  - `cost = [float("inf")] * n` creates the 1D distance array, and `next_cost = cost.copy()` performs an `O(V)` shallow copy each round so updates cannot chain within the same round.
  - In Python, `float("inf") + price` safely evaluates to `float("inf")`, which is never `< next_cost[v]`, eliminating the need for an explicit `if cost[u] != inf` guard (though keeping `int(cost[dst])` at return converts cleanly back to `int`).

---

## 2. Problem Reframing
- **In plain English:** Find the cheapest directed path from `src` to `dst` in a weighted flight graph that passes through at most `k` intermediate cities — which means the route can contain **at most `k + 1` flights (edges)**.
- **Input → Output:** City count `n`, directed weighted `flights` (`[u, v, price]`), `src`, `dst`, and stop limit `k` → the minimum total price using `<= k + 1` edges, or `-1` if no route reaches `dst` within the stop budget.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "cheapest total price ... using at most `k` intermediate stops" | Shortest path constrained by **edge count** (`<= k + 1` edges) → **Bounded Bellman-Ford** (or level-by-level BFS). |
| `2 <= n <= 100`, `0 <= len(flights) <= 4950`, `0 <= k < n` | `(k + 1) · E <= 100 × 4950 ≈ 5 × 10⁵` operations — fast, clean, and zero graph-construction overhead. |
| "Return `-1` if no route meets the stop limit" | Check if `cost[dst]` is still `inf` after `k + 1` rounds. |
| Direct edge list `[[u, v, price], ...]` already given | Bellman-Ford iterates directly over `flights` in `O(V)` space without building an adjacency list. |

**What this rules out:**
- **Plain Dijkstra (tracking one `distance[u]` per node):** A cheaper path to an intermediate city `u` may consume too many stops, blocking a slightly pricier but shorter-hop path that *can* still reach `dst` within `k` stops.
- **Unmemoized DFS backtracking:** Exploring all paths of length up to `k + 1` blows up exponentially (`O(V^(k+1))`) on dense graphs.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct 1 (Plain Dijkstra with a single `distance[u]`):** Pop the cheapest `(cost, city, stops)` and mark `city` settled on first pop.
  - **Counterexample:** `n = 4, flights = [[0, 1, 100], [1, 2, 100], [0, 2, 500], [2, 3, 100]], src = 0, dst = 3, k = 1` (at most 2 flights).
  - Plain Dijkstra reaches city `2` first via `0 -> 1 -> 2` for cost `200` (using 2 flights — 0 flights left, so it cannot fly `2 -> 3`) and marks `2` settled.
  - When `0 -> 2` arrives with cost `500` (using only 1 flight, so `0 -> 2 -> 3` for `600` is completely valid!), plain Dijkstra discards it because `500 > 200`, wrongly returning `-1` instead of `600`!
- **First instinct 2 (In-place Bellman-Ford without copying `cost`):** Relax directly inside a single `cost` array.
  - **Counterexample (Example 1):** `flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]]`, `src = 0, dst = 3, k = 1`.
  - In Round 1 alone, updating `cost` in place sets `cost[1] = 100`, immediately uses that to set `cost[2] = 200`, and immediately uses that to set `cost[3] = 400` — chaining **3 flights** in a single round and violating `k = 1`!

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** "At most `k` intermediate stops" is equivalent to **"at most `k + 1` edges."** Bellman-Ford's `r`-th round naturally discovers every shortest path using at most `r` edges — provided we freeze the previous round's array (`cost`) while writing into a fresh buffer (`next_cost`). Instead of tracking two competing dimensions `(cost, stops)` in a priority queue, Bellman-Ford sweeps cleanly across the stop dimension one round at a time.
- **State / Invariant:**
  - At the end of round `r` (`0 <= r <= k + 1`), `cost[v]` equals the exact minimum price to travel from `src` to `v` using **at most `r` flights** (or `inf` if unreachable in `<= r` flights).
  - Initializing `next_cost = cost.copy()` carries forward all routes using `<= r - 1` flights so `next_cost[v]` never worsens.
- **Transition / Progression:** For each round `1` through `k + 1`, copy `cost` into `next_cost`, scan every edge `(u, v, price)` in `flights`, and set `next_cost[v] = min(next_cost[v], cost[u] + price)`. Replace `cost = next_cost` at the end of the round. Because every flight reads strictly from round `r - 1`, each round extends paths by at most **one** flight.

---

## 6. Visual Dry Run
Tracing **Example 1:** `n = 4`, `flights = [[0,1,100], [1,2,100], [2,0,100], [1,3,600], [2,3,200]]`, `src = 0`, `dst = 3`, `k = 1` (`k + 1 = 2` rounds)

```text
Init (0 flights): cost = [0, inf, inf, inf]
```

| Round | Max Flights | Edge Relaxations (`cost[u] + price < next_cost[v]`) | Key Decision | `cost` (after round) |
| --- | --- | --- | --- | --- |
| 1 | 1 | `(0,1,100)`: `0+100 < inf` → `next_cost[1] = 100`. All other edges have `cost[u] = inf` → skipped. | `(1,2,100)` reads `cost[1]=inf` (NOT `next_cost[1]=100`), preventing 2-flight chaining. | `[0, 100, inf, inf]` |
| 2 | 2 (`k=1` stop) | `(1,2,100)`: `100+100 < inf` → `next_cost[2] = 200`; `(1,3,600)`: `100+600 < inf` → `next_cost[3] = 700`. | `(2,3,200)` reads `cost[2]=inf` (NOT `next_cost[2]=200`), blocking the illegal 2-stop `400` route! | `[0, 100, 200, 700]` |

**Finalize:** `cost[3] = 700` (finite) → return `700`.

---

## 7. Implementation Blueprint
1. **Initialize:** Create `cost = [float("inf")] * n` and set `cost[src] = 0`.
2. **Main Loop:** Run a loop `k + 1` times (representing `1` to `k + 1` allowed flights):
   - Snapshot the previous round: `next_cost = cost.copy()`.
3. **Update / Transition:** Iterate over every `[u, v, price]` in `flights`:
   - If `cost[u] + price < next_cost[v]`, update `next_cost[v] = cost[u] + price`.
   - After scanning all flights, commit the round: `cost = next_cost`.
4. **Finalize:** If `cost[dst] == float("inf")`, return `-1`; otherwise return `int(cost[dst])`. *(Note: An optional early-exit flag when a round makes zero updates can skip redundant rounds when `k` is large.)*

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `k == 0` (Example 3): `0` intermediate stops allows `k + 1 = 1` flight (direct flight only). Loop runs once and checks only direct edges `(src, dst)`.
  - `flights == []`: loop performs no updates, `cost[dst]` stays `inf`, returns `-1`.
  - Cycles in the flight graph (e.g., `0 -> 1 -> 2 -> 0` in Example 1): since all prices are `>= 1`, traversing a cycle can never beat an existing shorter price and never causes an infinite loop.
- **Implementation traps:**
  - **Off-by-one on loop count (`range(k)` instead of `range(k + 1)`):** `k` intermediate *stops* means `k + 1` *flights*. Running `k` rounds misses the final hop into `dst` (and breaks `k == 0` completely).
  - **Mutating `cost` in place instead of writing to `next_cost`:** Allows multiple flights to chain within a single round, violating the stop limit.
  - **Reading `next_cost[u]` instead of `cost[u]`:** Same chaining bug as in-place mutation — always read from `cost[u]` and write to `next_cost[v]`.
  - **Returning a `float` instead of `int`:** When initializing with `float("inf")`, arithmetic with finite ints stays `int`, but casting `int(cost[dst])` guards against accidental float values.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `743. Network Delay Time` | `run 743` | Unconstrained single-source shortest path with nonnegative weights, where plain Dijkstra replaces bounded Bellman-Ford. |
| `1514. Path with Maximum Probability` | Not in repo | Weighted shortest-path variant optimizing edge products without a hop constraint. |
| `1976. Number of Ways to Arrive at Destination` | Not in repo | Shortest-path problem with an extra dimension (counting optimal paths) alongside minimum distance. |
| `127. Word Ladder` | `run 127` | Unweighted shortest path by exact edge/hop count using level-by-level BFS, mirroring the hop-level view of this problem. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does `k` intermediate stops correspond to `k + 1` rounds of Bellman-Ford rather than `k` rounds?
2. What exact bug occurs if you update `cost[v]` in place during a Bellman-Ford round instead of reading from `cost[u]` and writing into `next_cost[v]`?
3. Give a minimal 4-node graph showing why plain Dijkstra (settling each node once on its cheapest cost) fails when there is a stop limit `k`.

</details>
