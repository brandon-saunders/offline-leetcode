# Preface: 684. Redundant Connection

> **Topic:** `graphs` · **Difficulty:** Medium · **Core Pattern:** Union-Find (Disjoint Set Union — Dynamic Cycle Detection)

---

## 1. Prerequisites & Core Concepts

### Disjoint Set Union (Union-Find)
- **What it is:** A forest-based data structure that maintains a partition of elements into disjoint connected components, supporting near-constant-time connectivity queries and component merges.
- **How it works:** Each element stores a pointer `parent[x]` toward the root representative of its component (`parent[r] == r` for a root). Two optimizations make operations effectively $O(1)$ amortized:
  1. **Path compression (or path halving):** During `find(x)`, redirect visited nodes closer to the root (`parent[x] = parent[parent[x]]`) so future lookups skip intermediate hops.
  2. **Union by size (or rank):** When merging two roots, attach the smaller component under the larger component's root to keep tree height logarithmic even before compression.
- **Key operations & costs:**
  - `find(x)` (find component root): $O(\alpha(n))$ amortized, where $\alpha$ is the inverse Ackermann function ($\le 4$ for all practical inputs).
  - `union(a, b)` (merge components of `a` and `b`): $O(\alpha(n))$ amortized; returns whether a merge happened or they were already connected.
  - Memory: $O(n)$ for `parent` and `size` arrays.
- **Python toolkit:**
  - This problem relies purely on Python built-ins — no standard-library imports are needed.
  - Allocate 1-indexed arrays directly with `parent = list(range(n + 1))` and `size = [1] * (n + 1)` so vertex label `v` maps straight to index `v` without `-1` index shifts.
  - Swap roots cleanly for union by size using tuple unpacking: `if size[left] < size[right]: left, right = right, left`.
  - Iterative path halving (`while parent[node] != node: parent[node] = parent[parent[node]]; node = parent[node]`) avoids recursion overhead and stack depth concerns.

---

## 2. Problem Reframing
- **In plain English:** You are given a connected undirected graph on `n` vertices that contains `n` edges — meaning it is a tree plus exactly one extra edge, which creates **one unique simple cycle**. Find the edge in that cycle that appears *last* in the input list `edges`.
- **Input → Output:** `edges`, a list of `n` undirected pairs `[a, b]` with vertices labeled `1..n` → the single pair `[a, b]` whose removal leaves a valid spanning tree (breaking ties by choosing the latest edge in `edges`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| Undirected graph with `n` vertices and `n` edges ("tree plus one extra edge") | Exactly one simple cycle exists; removing *any* edge on that cycle restores a tree. |
| "return the one appearing **last in the input list**" | Processing edges sequentially in input order means the very first edge that connects two already-connected vertices is automatically the *last* cycle edge in `edges`. |
| `3 <= n <= 1000`, edges added incrementally | Union-Find processes all `n` edges in $O(n \cdot \alpha(n))$ time and $O(n)$ space, easily beating $O(n^2)$ repeated DFS. |
| Undirected connectivity queries ("already in the same component?") | Classic Disjoint Set Union domain — no need to build an adjacency list or store full paths. |

**What this rules out:**
- **Topological Sort / Kahn's Algorithm (directed):** Designed for directed graphs. (Though iterative degree-1 leaf pruning *can* strip non-cycle branches in an undirected graph, Union-Find is simpler and finds the last cycle edge in a single pass.)
- **Shortest Path (BFS / Dijkstra):** We only care about connectivity and cycle creation, not distances or edge weights.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (flawed heuristic):** Track a `seen` set of vertices; return the first edge `[a, b]` where both `a` and `b` are already in `seen`.
- **Counterexample:** `edges = [[1, 2], [3, 4], [2, 3], [1, 4]]`.
  - After `[1, 2]` and `[3, 4]`, `seen = {1, 2, 3, 4}` consists of two *separate* components `{1, 2}` and `{3, 4}`.
  - When `[2, 3]` arrives, both `2` and `3` are already in `seen` — yet `[2, 3]` does **not** form a cycle; it bridges the two components! The actual cycle-closing edge is `[1, 4]`.
  - Simply knowing whether two vertices have been *visited* is not enough; you must know whether they belong to the **same connected component**.
- **Second instinct (brute-force connectivity):** Before adding each edge `[a, b]` to an adjacency list, run a full DFS/BFS from `a` to see if `b` is already reachable. This gives the right answer, but performs up to $n$ traversals of size $O(n)$, degrading to $O(n^2)$ time.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Imagine building the graph from scratch, one edge at a time, in the exact order given by `edges`. Every edge on the unique cycle except the last one connects two vertices that were not yet connected. The moment the *final* edge of that cycle arrives, all other cycle edges are already present — so its two endpoints already share a path and live in the same component!
- **State / Invariant:**
  - Before processing edge `edges[i]`, the Union-Find structure represents the exact connected components of the forest formed by `edges[0 .. i-1]` (which is acyclic by assumption that we haven't returned yet).
  - `find(u) == find(v)` holds if and only if there is already a path between `u` and `v` using earlier edges.
- **Transition / Progression:**
  - For each `[a, b]` in input order, compare `root(a)` and `root(b)`.
  - If `root(a) == root(b)`, adding `[a, b]` closes the unique cycle. Because there is only one extra edge in the entire graph, no later edge can be part of this cycle (any remaining edges must attach new tree branches). Therefore `[a, b]` is guaranteed to be the **last** cycle edge in `edges`, and we can return immediately.
  - Otherwise, merge the two components by size and continue.

---

## 6. Visual Dry Run
Tracing Example 2: `edges = [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]`

```text
Initial (1-indexed, ignoring index 0):
  parent = [0, 1, 2, 3, 4, 5]
  size   = [1, 1, 1, 1, 1, 1]
  components: {1}, {2}, {3}, {4}, {5}

Step 1: edge [1, 2]
  root(1)=1, root(2)=2 -> different -> union(1, 2): parent[2]=1, size[1]=2
  components: {1, 2}, {3}, {4}, {5}

Step 2: edge [2, 3]
  root(2)=1, root(3)=3 -> different -> union(1, 3): parent[3]=1, size[1]=3
  components: {1, 2, 3}, {4}, {5}

Step 3: edge [3, 4]
  root(3)=1, root(4)=4 -> different -> union(1, 4): parent[4]=1, size[1]=4
  components: {1, 2, 3, 4}, {5}

Step 4: edge [1, 4]
  root(1)=1, root(4)=1 -> SAME ROOT!  <-- key decision: 1 and 4 are already
  Path 1-2-3-4 exists; [1, 4] closes the unique cycle.    connected!
  Return [1, 4] immediately.

(Edge [1, 5] is never reached — it is a tree branch, not part of the cycle.)
```

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Let `n = len(edges)` (since vertices are `1..n` and there are `n` edges).
   - Create `parent` of length `n + 1` where `parent[i] = i`, and `size` of length `n + 1` initialized to `1`.
   - Define helper `root(node)` that follows `parent` pointers to the root while applying path halving (`parent[node] = parent[parent[node]]`).
2. **Main loop:**
   - Iterate through `[a, b]` in `edges` strictly in input order.
   - Compute `left = root(a)` and `right = root(b)`.
3. **Update / Transition:**
   - If `left == right`, immediately return `[a, b]`.
   - Otherwise, ensure `left` is the larger component (swap `left` and `right` if `size[left] < size[right]`), set `parent[right] = left`, and add `size[right]` into `size[left]`.
4. **Finalize:**
   - Because the input is guaranteed to contain a cycle, the loop always returns inside step 3 (return `[]` as a defensive fallback).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Minimum graph `n = 3` (a single triangle `[[1,2],[1,3],[2,3]]`) → returns `[2, 3]`.
  - Branches listed *after* the cycle closes (like `[1, 5]` in Example 2) → must not be chosen; early return on the cycle-closing edge handles this naturally.
  - Disconnected partial forests before the cycle closes (like `[[1,2],[3,4],[2,3],[1,4]]`) → Union-Find tracks each component independently until they merge.
- **Implementation traps:**
  - **0-indexed vs. 1-indexed vertices:** Vertices run from `1` to `n` inclusive! Allocating `range(n)` instead of `range(n + 1)` causes an `IndexError` on vertex `n`.
  - **Reversing edge endpoints:** Return `[a, b]` with its original endpoint order preserved.
  - **Re-reading `parent[a]` instead of `root(a)`:** Comparing `parent[a] == parent[b]` directly fails when path compression hasn't flattened both chains yet — always compare the returned roots `left == right`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `261. Graph Valid Tree` | Not in repo | Uses the exact same Union-Find cycle check, plus verifies that all `n` vertices end up in a single component (no extra/missing edges). |
| `323. Number of Connected Components in an Undirected Graph` | Not in repo | Uses Union-Find to count remaining components after merging all edges, without stopping at the first cycle. |
| `1319. Number of Operations to Make Network Connected` | Not in repo | Counts redundant cycle-closing edges via Union-Find to see if they suffice to connect all disconnected components. |
| `721. Accounts Merge` | Not in repo | Applies Union-Find over string keys (emails) to partition entities into connected components rather than detecting a cycle. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is the *first* edge whose endpoints already share a Union-Find root guaranteed to be the *last* removable edge in the input list?
2. Give a small counterexample showing why checking `a in seen and b in seen` (instead of Union-Find) fails to detect cycles.
3. Why must we allocate `parent` with length `len(edges) + 1`, and why should we compare `root(a) == root(b)` rather than `parent[a] == parent[b]`?

</details>
