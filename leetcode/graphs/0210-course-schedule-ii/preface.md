# Preface: 210. Course Schedule II

> **Topic:** `graphs` · **Difficulty:** Medium · **Core Pattern:** Topological Sort (Kahn's Algorithm / BFS)

---

## 1. Prerequisites & Core Concepts
### Directed Acyclic Graph (DAG) & Topological Ordering
- **What it is:** A directed graph where edges express precedence (`u -> v` means "`u` must come before `v`"). A topological order is a linear sequence of all vertices such that every directed edge points strictly forward in the sequence.
- **How it works:** A finite directed graph admits a topological order **if and only if** it contains no directed cycles (it is a DAG). Any vertex with **indegree `0`** (zero incoming edges) has no unmet prerequisites and can safely be placed next.
- **Key operations & costs:**
  - Build adjacency list + indegree array: `O(V + E)` time, `O(V + E)` space.
  - Pop a zero-indegree vertex and decrement neighbors' indegrees: `O(1)` per vertex and `O(1)` per edge, totaling `O(V + E)`.

### Kahn's Algorithm (BFS Topological Sort)
- **What it is:** An iterative queue-based algorithm that peels off zero-indegree nodes layer by layer, recording them into the output order as their dependencies are satisfied.
- **How it works:** Seed a FIFO queue with every node whose initial indegree is `0`. Each time you pop a node, append it to `order` and decrement the indegree of each outgoing neighbor; whenever a neighbor's indegree drops to `0`, enqueue it. If the final `order` contains fewer than `V` nodes, the remaining nodes are locked in at least one cycle.
- **Key operations & costs:**
  - `deque.append(x)` / `deque.popleft()`: `O(1)` time.
  - Total runtime across all vertices and edges: `O(V + E)` time, `O(V + E)` space.
- **Python toolkit:**
```python
from collections import deque
```
  - `deque(iterable)` seeds the queue in one pass (e.g. from a generator of all zero-indegree courses), giving `O(1)` `popleft()` instead of `list.pop(0)`'s `O(V)` shift.
  - Use `[[] for _ in range(numCourses)]` for the adjacency list — never `[[]] * numCourses`, which aliases every slot to the same inner list.
  - A plain `list` of length `numCourses` (`[0] * numCourses`) stores integer indegrees with `O(1)` indexed updates.

---

## 2. Problem Reframing
- **In plain English:** You have `numCourses` labeled `0` to `numCourses - 1` and a list of prerequisite pairs `[a, b]` meaning `b` must be completed before `a`. Produce any complete ordering of all courses that respects every prerequisite, or return an empty list if a circular dependency makes completion impossible.
- **Input → Output:** Given integer `numCourses` and edge list `prerequisites` (`[course, prereq]`), return a `list[int]` of length `numCourses` containing a valid completion order, or `[]` if no valid order exists.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "requires completing course `b` before course `a`" | Directed dependency edges `b -> a` (watch the reversed pair order `[a, b]`). |
| "Return a list containing all courses in a legal completion order. Any valid order is accepted." | Textbook topological sort — not a shortest path, and no tie-breaking heap is required. |
| "If completing every course is impossible, return `[]`" | Built-in cycle detection is required; return `[]` if fewer than `V` nodes can be ordered. |
| `1 <= numCourses <= 2000`, `0 <= len(prerequisites) <= numCourses * (numCourses - 1)` | Dense graphs can have up to `~4 × 10⁶` edges; `O(V + E)` is ideal, while `O(V² + E)` scanning or repeated DFS restarts waste time on large sparse graphs. |

**What this rules out:**
- **Union-Find (Disjoint Set):** Works only for undirected connectivity/cycles; it cannot capture edge direction (`b -> a` vs `a -> b`), so a valid diamond DAG (`0->1, 0->2, 1->3, 2->3`) would falsely look like a cycle.
- **Dijkstra / Shortest-Path BFS:** Edges represent ordering constraints, not weights or hop distances to minimize.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Repeatedly scan all `numCourses` courses in each round to find an untaken course with `0` remaining prerequisites (brute force `O(V² + E)`), **or** build edges in the input order `a -> b` instead of `b -> a`.
- **Counterexample / Bottleneck:**
  - **Wrong edge direction:** On `numCourses = 2, prerequisites = [[1, 0]]`, storing `1 -> 0` gives `needed[0] = 1, needed[1] = 0`, producing `[1, 0]` — taking course `1` *before* its prerequisite `0`!
  - **Repeated linear scan bottleneck:** On `numCourses = 2000` with a simple chain `0 -> 1 -> ... -> 1999`, scanning all `V` courses each round does `V(V + 1)/2 ≈ 2 × 10⁶` checks when a queue touches each vertex once (`2000` pops).
  - **Missing cycle check:** On `numCourses = 3, prerequisites = [[1, 0], [2, 1], [1, 2]]`, course `0` completes (`order = [0]`), then `1` and `2` each stay stuck at indegree `1`. Returning `order` directly would emit a partial list `[0]` instead of `[]`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** A course becomes eligible to take at the *exact moment* its last unmet prerequisite finishes. By tracking each course's remaining prerequisite count (indegree) and enqueueing courses the instant that count hits `0`, we never need to rescan waiting courses.
- **State / Invariant:**
  - `following[u]` holds every course that directly waits on `u` (`u -> v`).
  - `needed[v]` is the exact number of prerequisites of `v` that have **not yet been popped** from the queue.
  - `queue` contains only courses with `needed[c] == 0` that have not yet been placed in `order`.
  - Every course already in `order` has all of its prerequisites strictly earlier in `order`.
- **Transition / Progression:** Popping `course` from `queue` commits it to `order` and decrements `needed[dep]` for each `dep` in `following[course]`. Because `needed[dep]` only ever decreases and each edge is processed once, `dep` enters `queue` at most once (when `needed[dep]` transitions `1 -> 0`). When `queue` empties, either `len(order) == numCourses` (valid topological sort) or the remaining nodes all have `needed > 0`, which mathematically proves they contain a directed cycle.

*(Alternative mental model: 3-color DFS postorder — mark nodes `0` unvisited, `1` visiting/on-stack, `2` done; a back-edge to a `1` node detects a cycle, appending on exit produces reverse topological order, and reversing at the end gives the answer.)*

---

## 6. Visual Dry Run
Trace on **Example 2**: `numCourses = 4, prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]`

```text
Directed graph (prereq -> course):     Initial indegrees (needed):
      0                                 0: 0  <-- ready!
     / \                                1: 1  (waits on 0)
    v   v                               2: 1  (waits on 0)
    1   2                               3: 2  (waits on 1, 2)
     \ /
      v
      3

Step | Pop | order       | Decremented neighbors       | needed [0..3] | queue (after)
-----+-----+-------------+-----------------------------+---------------+--------------
Init |  -  | []          | seed needed[c] == 0         | [0, 1, 1, 2]  | [0]
  1  |  0  | [0]         | 1: 1->0 (enq), 2: 1->0 (enq)| [0, 0, 0, 2]  | [1, 2]
  2  |  1  | [0, 1]      | 3: 2->1 (still >0, wait!)   | [0, 0, 0, 1]  | [2]
  3  |  2  | [0, 1, 2]   | 3: 1->0 (enq!)              | [0, 0, 0, 0]  | [3]
  4  |  3  | [0, 1, 2, 3]| (none)                      | [0, 0, 0, 0]  | []

Check: len(order) == 4 == numCourses -> return [0, 1, 2, 3] (valid order!)
```

Key decision at **Step 2**: Course `3` is visited when `1` finishes, reducing `needed[3]` from `2` to `1`. We must **not** enqueue `3` yet — it only enters the queue at **Step 3** once `2` also finishes and `needed[3]` hits `0`.

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Allocate an adjacency list `following` of `numCourses` empty lists and an indegree array `needed` of `numCourses` zeros.
   - For each `[course, prereq]` in `prerequisites`, append `course` to `following[prereq]` and increment `needed[course]`.
   - Seed a `deque` with every course `c` in `0 .. numCourses - 1` where `needed[c] == 0`, and initialize an empty `order` list.
2. **Main loop:**
   - While `queue` is non-empty, pop from the left (`course`) and append `course` to `order`.
3. **Update / Transition:**
   - For each `dependent` in `following[course]`, decrement `needed[dependent]` by `1`.
   - If `needed[dependent]` reaches `0`, append `dependent` to the right end of `queue`.
4. **Finalize:**
   - If `len(order) == numCourses`, return `order`; otherwise return `[]` (a cycle prevented the remaining courses from reaching indegree `0`).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `prerequisites = []` (e.g., `numCourses = 1` or `numCourses = 5`): Every course starts with indegree `0`; all enter the queue immediately and return `[0, 1, ..., numCourses - 1]`.
  - **Disconnected graph with a cycle in one component:** E.g., `numCourses = 4, prerequisites = [[2, 3], [3, 2]]`. Courses `0` and `1` finish cleanly (`order = [0, 1]`), but `len(order) != 4`, so we correctly return `[]`.
- **Implementation traps:**
  - **Reversed edge unpacking:** Each pair is `[course, prereq]` (`a` depends on `b`), so the edge goes `prereq -> course` and `needed[course] += 1` — swapping them produces the reverse order!
  - **Forgetting to check `len(order) == numCourses`:** Returning `order` unconditionally leaks partial orderings whenever cycles exist.
  - **Enqueueing on decrement instead of `== 0`:** Enqueueing a node whenever its indegree decreases causes duplicate entries and violates ordering constraints on diamond dependencies.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `207. Course Schedule` | `run 207` | Feasibility-only twin: uses the exact same Kahn's BFS / 3-color DFS, returning `bool` (`taken == numCourses`) instead of the ordering list. |
| `2115. Find All Possible Recipes from Given Supplies` | Not in repo | Applies Kahn's topological sort where initial `supplies` act as indegree-`0` sources that unlock dependent recipes. |
| `269. Alien Dictionary` | Not in repo | Builds the directed dependency graph implicitly by comparing adjacent sorted words, then runs topological sort with cycle detection. |
| `802. Find Eventual Safe States` | Not in repo | Uses directed cycle analysis (reverse-graph Kahn's algorithm or 3-color DFS) to find all nodes that never enter a cycle. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Given a pair `[a, b]` in `prerequisites`, which way should the directed edge point in Kahn's algorithm, and which vertex's indegree gets incremented?
2. Why does `len(order) < numCourses` after the BFS queue empties guarantee that the graph contains a directed cycle?
3. In a diamond graph (`0 -> 1, 0 -> 2, 1 -> 3, 2 -> 3`), what prevents vertex `3` from being enqueued twice or scheduled before both `1` and `2` finish?

</details>
