# Preface: 1584. Min Cost to Connect All Points

> **Topic:** `advanced-graphs` · **Difficulty:** Medium · **Core Pattern:** Dense Prim's Algorithm (Minimum Spanning Tree)

---

## 1. Prerequisites & Core Concepts

### Minimum Spanning Tree (MST) & the Cut Property
- **What it is:** A subset of `n - 1` edges connecting all `n` vertices of an undirected weighted graph with no cycles and the smallest possible total edge weight.
- **How it works:** By the **Cut Property**, for any partition of the vertices into two non-empty sets `S` (in the tree) and `V \ S` (not yet in the tree), the minimum-weight edge crossing between `S` and `V \ S` is guaranteed to belong to some MST.
- **Key operations & costs (Dense Prim's on a Complete Graph):**
  - `n` vertex-selection scans over `min_dist`: `n × O(n) = O(n²)`
  - `n` relaxation passes updating distances to unvisited vertices: `n × O(n) = O(n²)`
  - Space: `O(n)` (no edge list and no heap!)

### Dense Prim's vs. Heap Prim's / Kruskal's
- **What it is:** Prim's algorithm grows a single connected tree one vertex at a time from an arbitrary root (e.g. vertex `0`). On a **dense / complete graph** (`E = Θ(n²)`), scanning an `O(n)` array beats maintaining an `O(n²)` edge list or priority queue!
- **Comparison:**
  - **Dense Prim's (array scan):** `O(n²)` time, `O(n)` space — optimal here.
  - **Heap Prim's / Kruskal's (Union-Find):** `O(n² log n)` time, `O(n²)` space — must generate and sort/heapify all `n(n - 1)/2` edges.
- **Python toolkit:**
  - Uses only Python built-ins—no standard-library imports are needed for Dense Prim's.
  - `float("inf")` serves as the initial sentinel distance for unreached points.
  - `min((v for v in range(n) if not visited[v]), key=min_dist.__getitem__)` cleanly finds the closest unvisited vertex in `O(n)` time, and `abs(ux - vx) + abs(uy - vy)` computes Manhattan distance on the fly without storing an `n × n` matrix.

---

## 2. Problem Reframing
- **In plain English:** Given `n` 2D points where any pair can be wired together at a cost equal to their Manhattan distance `|x₁ - x₂| + |y₁ - y₂|`, find the cheapest way to connect all `n` points into a single tree.
- **Input → Output:** List `points` of `[x, y]` coordinates → integer minimum total Manhattan cost (`0` if `len(points) == 1`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "minimum total cost to connect all points so that exactly one simple path exists between each pair" | Exact definition of a **Minimum Spanning Tree (MST)** |
| "connect any pair of points" (implicit complete graph) | Edge count is `E = n(n - 1)/2 = Θ(n²)` → **dense graph**, favoring array-based Prim's |
| `1 <= len(points) <= 1000` | `n² = 10⁶` runs in milliseconds in `O(n²)` time and `O(n)` space without allocating `5 × 10⁵` edge tuples |

**What this rules out:**
- **Shortest Path / Dijkstra's Algorithm:** Dijkstra minimizes cumulative distance from a single source, not total sum of tree edges.
- **Single-path / Nearest-Neighbor Chain (TSP-style):** A tree can branch with vertices of degree `≥ 3`; restricting to a single path overpays dramatically.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either (a) greedily extend a single chain from the *most recently added* point to its nearest unvisited neighbor, or (b) materialize all `n(n - 1)/2` edges and run Kruskal's algorithm.
- **Counterexample / Bottleneck:**
  - *Nearest-neighbor chain fails* on a 4-point star `[[0,0], [1,0], [0,2], [0,-2]]`: starting at `(0,0)`, chaining `(0,0) → (1,0) → (0,2) → (0,-2)` costs `1 + 3 + 4 = 8`, whereas branching from `(0,0)` to all three points costs only `1 + 2 + 2 = 5`.
  - *Materializing all edges (Kruskal's):* Correct, but when `n = 1000` it builds and sorts `499,500` edge tuples (`O(n² log n)` time, `O(n²)` memory), doing ~10× more work and memory allocation than Dense Prim's `O(n²)` / `O(n)` array scan.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** To find the cheapest edge crossing from the growing MST `S` to `V \ S`, you do *not* need to remember every edge between `S` and an unvisited point `v`—you only need the **single cheapest** distance from *any* point in `S` to `v`. Whenever a new point `u` joins `S`, update each unvisited `v` with `min(min_dist[v], dist(u, v))`.
- **State / Invariant:**
  - `visited[v]` is `True` iff vertex `v` is already inside the MST `S`.
  - For every unvisited vertex `v`, `min_dist[v]` holds `min_{w ∈ S} manhattan(w, v)` (or `0` for vertex `0` before round 1).
- **Transition / Progression:** Each of the `n` rounds selects the unvisited `u` minimizing `min_dist[u]` (valid by the Cut Property), marks `visited[u] = True`, adds `min_dist[u]` to `total`, and relaxes `min_dist[v]` for every remaining unvisited `v` against `u`.

---

## 6. Visual Dry Run
Trace on Example 1: `points = [0:(0,0), 1:(2,2), 2:(3,10), 3:(5,2), 4:(7,0)]`.

```text
Init: visited = [F, F, F, F, F],  min_dist = [0, inf, inf, inf, inf],  total = 0

Round 1: pick u = 0 (cost 0) -> total = 0, visited = [T, F, F, F, F]
  relax from 0(0,0): d(0,1)=4, d(0,2)=13, d(0,3)=7, d(0,4)=7
  min_dist = [0, 4, 13, 7, 7]

Round 2: pick u = 1 (cost 4) -> total = 4, visited = [T, T, F, F, F]
  relax from 1(2,2): d(1,2)=9 (<13), d(1,3)=3 (<7), d(1,4)=7 (==7)
  min_dist = [0, 4, 9, 3, 7]

Round 3: pick u = 3 (cost 3) -> total = 7, visited = [T, T, F, T, F]
  relax from 3(5,2): d(3,2)=10 (>=9), d(3,4)=4 (<7)
  min_dist = [0, 4, 9, 3, 4]      <-- notice 2 keeps its cheaper link to 1 (cost 9)!

Round 4: pick u = 4 (cost 4) -> total = 11, visited = [T, T, F, T, T]
  relax from 4(7,0): d(4,2)=14 (>=9)
  min_dist = [0, 4, 9, 3, 4]

Round 5: pick u = 2 (cost 9) -> total = 20, visited = [T, T, T, T, T]
  all visited -> RETURN 20  (tree edges: 0-1:4, 1-3:3, 3-4:4, 1-2:9)
```

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Set `n = len(points)`, `visited = [False] * n`, `min_dist = [float("inf")] * n`, `min_dist[0] = 0`, and `total = 0`.
2. **Main loop (`n` rounds):**
   - Find the unvisited index `u` with the smallest `min_dist[u]`.
   - Mark `visited[u] = True` and add `min_dist[u]` to `total`.
3. **Update / Transition:**
   - Unpack `(ux, uy) = points[u]`.
   - For every unvisited index `v` with coordinates `(vx, vy)`:
     - Compute `dist = abs(ux - vx) + abs(uy - vy)`.
     - If `dist < min_dist[v]`, set `min_dist[v] = dist`.
4. **Finalize:**
   - After all `n` vertices have been added, return `total`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `n == 1`: Round 1 picks `u = 0` with `min_dist[0] = 0`, adds `0`, no unvisited vertices remain, returns `0`.
  - Negative / extreme coordinates (`[-10⁶, 10⁶]`): Manhattan distance between two points can reach `4 × 10⁶`, and MST total up to `~4 × 10⁹`—Python arbitrary-precision ints handle this effortlessly, and `float("inf")` safely dominates any finite distance.
- **Implementation traps:**
  - **Confusing Prim's update with Dijkstra's:** Never write `min_dist[u] + dist < min_dist[v]`! Prim's tracks the single-edge weight `dist` to the *tree*, not cumulative distance from point `0`.
  - **Forgetting to skip `visited[v]` when picking `u`:** Re-selecting an already-visited node (whose `min_dist` stays small, like `min_dist[0] = 0`) causes infinite re-selection of vertex `0` and leaves other points unconnected.
  - **Using Euclidean distance instead of Manhattan distance:** Remember `abs(x1 - x2) + abs(y1 - y2)`, not `sqrt(...)`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `743. Network Delay Time` | `run 743` | Dijkstra vs. Prim's: identical greedy frontier expansion, but Dijkstra minimizes `dist[u] + w` from the source while Prim's minimizes `w` to the tree. |
| `684. Redundant Connection` | `run 684` | Uses Union-Find cycle detection, the exact building block behind the Kruskal's MST alternative to Prim's. |
| `1697. Checking Existence of Edge Length Limited Paths` | Not in repo | Sorts weighted edges and merges components with Union-Find—the same offline edge-ordering paradigm as Kruskal's MST. |
| `1319. Number of Operations to Make Network Connected` | Not in repo | Connects all nodes with `n - 1` spanning edges in an unweighted graph vs. minimum-weight spanning tree here. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does array-based Dense Prim's (`O(n²)` time, `O(n)` space) outperform Kruskal's and Heap Prim's (`O(n² log n)` time, `O(n²)` space) on this problem?
2. What is the single line that distinguishes Prim's relaxation rule from Dijkstra's relaxation rule?
3. What does `min_dist[v]` guarantee at the start of every round for every unvisited vertex `v`?

</details>
