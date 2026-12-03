# Preface: 133. Clone Graph

> **Topic:** `graphs` · **Difficulty:** Medium · **Core Pattern:** Graph Traversal (DFS/BFS) with Original-to-Clone Hash Map

---

## 1. Prerequisites & Core Concepts

### Graph Traversal with a Correspondence Map (`original -> clone`)
- **What it is:** Visiting every reachable vertex and edge of a graph using DFS or BFS while maintaining a dictionary that maps each original `Node` object to its newly allocated clone `Node`.
- **How it works:** In a general graph (unlike a tree), two paths can converge on the same vertex and cycles can lead back to an already-visited ancestor. The map `copies` solves **both** problems at once: it acts as the `visited` set (preventing infinite loops) and supplies the exact existing clone reference whenever a node is encountered again (preserving graph topology without creating duplicate nodes).
- **Key operations & costs:**
  - Hash map lookup / insert `copies[node]`: $O(1)$ average
  - Visit every vertex once and copy every adjacency entry once: $O(V + E)$ total time
  - Auxiliary map + traversal stack (excluding the returned graph itself): $O(V)$ space
- **Python toolkit:**
  - Uses only Python built-ins — no standard-library imports required.
  - Built-in `dict` (`copies = {}`) can key directly on `Node` instances because user-defined Python classes without a custom `__eq__` hash by object identity (`id`), guaranteeing distinct entries per node even if values were not unique.
  - Built-in `list` works cleanly as an explicit iterative DFS stack (`stack.append(neighbor)`, `stack.pop()`), or Python's call stack works directly for recursive DFS since `V <= 100`.

---

## 2. Problem Reframing
- **In plain English:** Construct an exact structural twin of a connected undirected graph so that every node has the same `val` and mirrors the same neighbor connections, but zero `Node` objects or `neighbors` lists are shared with the original graph.
- **Input → Output:** Given a reference `node` (or `None`) to one vertex in a connected undirected graph, return the corresponding cloned `Node` (or `None` if `node is None`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "deep copy of that graph... independent of the originals, while preserving values and connections" | Every original node must correspond to **exactly one** cloned node — requires an `original -> clone` dictionary |
| Undirected graph with cycles (Example 1: `1—2—3—4—1`) | Every edge `u—v` is bidirectional (`v` in `u.neighbors` and `u` in `v.neighbors`), creating 2-cycles immediately; you **must** register `copies[u]` *before* traversing `u.neighbors` |
| `0 <= V <= 100`, connected graph, possible `None` input | Handle `node is None` up front; both recursive DFS and iterative DFS/BFS easily run in $O(V + E)$ time and $O(V)$ space |

**What this rules out:**
- **Shallow copy (`Node(node.val, node.neighbors)` or `list(node.neighbors)`):** Copying the list still points at original `Node` objects rather than cloned ones.
- **Tree-style recursion without a map:** Works only on acyclic trees with no shared children; on any undirected graph with at least one edge, `u -> v -> u` causes immediate infinite recursion.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (clone after recursing / plain `visited` set):**
  1. Storing only a `visited = set()` tells you *that* you already saw neighbor `v`, but doesn't give you a pointer to `v`'s clone so you can append it to `u_clone.neighbors`.
  2. Creating `copies[u] = clone` *after* recursively cloning all of `u`'s neighbors instead of *before* causes infinite recursion on the very first undirected edge.
- **Counterexample:** Take a 2-node graph `1 — 2`:
  - `dfs(1)` sees neighbor `2` and calls `dfs(2)` before storing `copies[1]`.
  - `dfs(2)` sees neighbor `1`, finds `1 not in copies`, and calls `dfs(1)` again → `RecursionError`!
  - Even with a 2-pass fix, creating a fresh `Node(neighbor.val)` every time a neighbor is seen breaks the cycle into duplicate disconnected nodes (`1' -> 2' -> 1''` instead of `1' <-> 2'`).

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Decouple **node creation** from **edge wiring**. Create a shell clone `Node(v.val)` (with an empty `neighbors` list) the *instant* vertex `v` is first discovered and record `copies[v] = clone` immediately. Once `copies[v]` exists in the map, any other node — even an ancestor still in progress — can wire an edge to `copies[v]` right away while `copies[v]`'s own neighbors are filled in later.
- **State / Invariant:**
  - `copies`: maps every discovered original `Node` to its unique cloned `Node`.
  - **Key invariant (Iterative DFS):** Every node popped from `stack` is already in `copies`, and each original node is pushed onto `stack` **exactly once** (at the moment it is added to `copies`). Therefore, its `copies[original].neighbors` list is populated exactly once, with one cloned reference per original neighbor.
- **Transition / Progression:** Pop `original` from `stack`. For each `neighbor` in `original.neighbors`:
  1. If `neighbor` is not yet in `copies`, allocate `copies[neighbor] = Node(neighbor.val)` and push `neighbor` onto `stack`.
  2. Unconditionally append `copies[neighbor]` to `copies[original].neighbors` (whether `neighbor` was newly created or already existed in `copies`).

---

## 6. Visual Dry Run
Example 1: 4-cycle `1—2—3—4—1` (`1:[2,4], 2:[1,3], 3:[2,4], 4:[1,3]`), starting at `node = 1` (using Iterative DFS; `k'` denotes the clone of `k`).

```text
Init:  copies = {1: 1'}                      stack = [1]

Pop 1 (neighbors: [2, 4]):
  - 2 not in copies -> create 2', push 2;    1'.neighbors = [2']
  - 4 not in copies -> create 4', push 4;    1'.neighbors = [2', 4']
  State: copies = {1:1', 2:2', 4:4'}         stack = [2, 4]

Pop 4 (neighbors: [1, 3]):
  - 1 IN copies     -> reuse 1' (no push!);  4'.neighbors = [1']   <-- cycle handled!
  - 3 not in copies -> create 3', push 3;    4'.neighbors = [1', 3']
  State: copies = {1:1', 2:2', 3:3', 4:4'}   stack = [2, 3]

Pop 3 (neighbors: [2, 4]):
  - 2 IN copies     -> reuse 2' (no push!);  3'.neighbors = [2']
  - 4 IN copies     -> reuse 4' (no push!);  3'.neighbors = [2', 4']
  State: copies = {1:1', 2:2', 3:3', 4:4'}   stack = [2]

Pop 2 (neighbors: [1, 3]):
  - 1 IN copies     -> reuse 1' (no push!);  2'.neighbors = [1']
  - 3 IN copies     -> reuse 3' (no push!);  2'.neighbors = [1', 3']
  State: stack = [] (done)

Return copies[1] = 1'  -->  1':[2',4'], 2':[1',3'], 3':[2',4'], 4':[1',3']
```

---

## 7. Implementation Blueprint
1. **Initialize:** Guard against the empty graph: if `node is None`, return `None`. Create `copies = {node: Node(node.val)}` and initialize `stack = [node]` (or in recursive DFS, start with an empty `copies = {}` and call `dfs(node)`).
2. **Main loop (Iterative DFS):** While `stack` is non-empty, pop `original`.
3. **Update / Transition:** For every `neighbor` in `original.neighbors`:
   - If `neighbor` is not in `copies`, create `copies[neighbor] = Node(neighbor.val)` and push `neighbor` onto `stack`.
   - Append `copies[neighbor]` to `copies[original].neighbors`.
4. **Finalize:** Return `copies[node]`.

*(Recursive DFS equivalent: if `original in copies`, return `copies[original]`; otherwise allocate `clone = Node(original.val)`, store `copies[original] = clone` **first**, append `dfs(neighbor)` for each neighbor, and return `clone`.)*

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `node is None` (Example 3, 0 nodes) → must return `None` before accessing `node.val`.
  - Single isolated node with empty `neighbors` (Example 2, `adjList = [[]]`) → creates `Node(1)` with `neighbors = []`, loop finishes cleanly, returns the new `Node(1)` (distinct from the input object).
  - Complete graph / dense cycles (`V = 100`) → every edge is traversed once from each endpoint without duplicating clones.
- **Implementation traps:**
  - **Appending the original `neighbor` instead of `copies[neighbor]`:** A classic typo (`copies[original].neighbors.append(neighbor)`) passes value checks but fails deep-copy identity checks!
  - **Only appending inside the `if neighbor not in copies:` branch:** If you indent `copies[original].neighbors.append(copies[neighbor])` inside the `if` block, back-edges and cross-edges to already-discovered nodes are dropped! The append must happen for **every** neighbor.
  - **Storing `copies[original] = clone` after recursing (recursive DFS):** Triggers infinite recursion on the first undirected edge.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `138. Copy List with Random Pointer` | `run 138` | Exact same `original -> clone` hash map deep-copy pattern to resolve arbitrary forward/backward/cycle links, applied to a linked list with `next` and `random` pointers. |
| `785. Is Graph Bipartite` | Not in repo | Traverses an undirected graph storing per-node state in a map/array upon first discovery, relying on the same discovery-time marking invariant to handle cycles. |
| `200. Number of Islands` | `run 200` | Core DFS/BFS graph traversal and visited-state discipline, applied to an implicit 2D grid rather than explicit `Node` adjacency lists. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does the `copies` hash map need to map `original -> clone` instead of just using a `visited` set of original nodes?
2. In the iterative DFS loop, why must `copies[original].neighbors.append(copies[neighbor])` execute **outside** the `if neighbor not in copies:` check?
3. In recursive DFS, what happens on a 2-node graph `1—2` if you assign `copies[original] = clone` *after* the neighbor loop instead of *before* it?

</details>
