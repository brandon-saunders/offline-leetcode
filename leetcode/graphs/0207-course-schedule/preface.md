# Preface: 207. Course Schedule

> **Topic:** `graphs` · **Difficulty:** Medium · **Core Pattern:** Topological Sort (Kahn's Algorithm / Directed Cycle Detection)

---

## 1. Prerequisites & Core Concepts

### Directed Acyclic Graph (DAG) & Kahn's Algorithm (BFS Topological Sort)
- **What it is:** A directed graph represents ordering constraints (`u -> v` means "`u` must happen before `v`"). A **topological ordering** lists every vertex so that every directed edge points forward; such an ordering exists **if and only if** the graph has no directed cycle (i.e., it is a DAG).
- **How it works:** Track each vertex's **indegree** (number of unmet incoming prerequisites). Vertices with indegree `0` have no blockers and can be taken immediately. Kahn's algorithm puts all indegree-`0` vertices in a FIFO queue, repeatedly removes one, decrements the indegree of its outgoing neighbors, and enqueues any neighbor whose indegree reaches `0`. If every vertex is processed (`completed == V`), the graph is acyclic; otherwise, the unprocessed vertices contain (or depend on) a cycle.
- **Key operations & costs:**
  - Build adjacency list (`prereq -> course`) and indegree array: $O(V + E)$
  - Enqueue / dequeue each vertex at most once: $O(V)$
  - Decrement indegree once per directed edge: $O(E)$
  - Total: $O(V + E)$ time, $O(V + E)$ space
- **Python toolkit:**
```python
from collections import deque
```
  - `deque(c for c in range(numCourses) if unmet[c] == 0)` seeds the BFS frontier in one pass with $O(1)$ `popleft()` and `append()`.
  - Build the adjacency list with `[[] for _ in range(numCourses)]` and indegree counts with `[0] * numCourses` since course IDs are dense integers `0..numCourses - 1`.

### Alternative Perspective: 3-State DFS Cycle Detection
- **What it is:** A DFS that marks each vertex as `0` (unvisited), `1` (visiting — currently on the active recursion stack), or `2` (done — fully explored and verified cycle-free).
- **How it works:** Encountering a neighbor in state `1` proves a back-edge to an active ancestor (a directed cycle), while encountering state `2` skips already-verified subgraphs in $O(1)$, achieving the same $O(V + E)$ bound.

---

## 2. Problem Reframing
- **In plain English:** Model each prerequisite `[course, prereq]` as a directed edge `prereq -> course`. Determine whether the resulting directed graph is a **DAG** (contains no directed cycle), which is equivalent to asking whether all `numCourses` courses can be ordered topologically.
- **Input → Output:** Given integer `numCourses` (`V`) and list of distinct pairs `prerequisites` (`E`, where `[a, b]` means `b` before `a`), return `True` if all `numCourses` courses can be completed and `False` if a cyclic dependency blocks completion.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "`[a, b]` means course `b` must be completed before course `a`" | Directed dependency edges `b -> a` — watch the direction carefully! |
| "possible to finish **all** courses while respecting these requirements" | Existence of a valid topological sort $\iff$ directed graph has no cycle |
| `1 <= numCourses <= 2000`, `0 <= len(prerequisites) <= 5000` | Sparse directed graph; $O(V + E)$ (Kahn's BFS or 3-state DFS) runs in microseconds, while $O(V \cdot (V + E))$ per-node search does up to $\sim 1.4 \times 10^7$ ops |

**What this rules out:**
- **Union-Find (Disjoint Set Union):** Union-Find detects cycles in *undirected* graphs only; a directed diamond (`0 -> 1`, `0 -> 2`, `1 -> 3`, `2 -> 3`) is a valid DAG with no directed cycle, yet Union-Find would falsely flag a cycle!
- **2-state DFS (`visited` set only):** Confuses harmless diamond reconvergence with an actual directed cycle (see Section 4).

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (2-state visited DFS):** Run DFS from each course with a single `visited` set and return `False` whenever you see an already-visited node.
- **Counterexample (Diamond DAG):** `numCourses = 4`, `prerequisites = [[1,0],[2,0],[3,1],[3,2]]` (edges `0 -> 1 -> 3` and `0 -> 2 -> 3`).
  - DFS explores `0 -> 1 -> 3`, marking `{0, 1, 3}` visited, then backtracks to `0` and explores `0 -> 2 -> 3`.
  - Seeing `3` already in `visited` looks like a cycle to 2-state DFS and wrongly returns `False`, even though `[0, 1, 2, 3]` finishes every course!
- **Second instinct (fresh DFS from every node):** Running an independent search from each course `start` to check if `start` can reach itself is correct, but takes $O(V \cdot (V + E))$ time by re-traversing the same acyclic subgraphs repeatedly.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight (Kahn's Algorithm):** A course can be taken as soon as its unmet prerequisite count hits `0`. Peeling off zero-indegree courses one by one simulates actually taking the schedule: any course stuck in (or downstream of) a directed cycle will *always* have at least one unmet prerequisite inside the cycle, so its indegree can never reach `0`.
- **State / Invariant:**
  - `dependents[p]`: list of courses unlocked when prerequisite `p` is finished (`p -> c`).
  - `unmet[c]`: exact number of prerequisites of course `c` that have **not yet been completed**.
  - `available`: FIFO queue containing every uncompleted course whose `unmet[c]` has reached `0`.
  - `completed`: exact count of courses popped from `available` so far.
- **Transition / Progression:** Pop a ready `course` from `available` and increment `completed`. For each `following` in `dependents[course]`, decrement `unmet[following]` by `1`; the exact moment `unmet[following] == 0`, push `following` into `available`. Since every course's indegree can hit `0` at most once, each vertex is enqueued at most once and each edge is relaxed at most once.

---

## 6. Visual Dry Run
Illustrative Diamond DAG: `numCourses = 4`, `prerequisites = [[1,0],[2,0],[3,1],[3,2]]`

```text
Edges (prereq -> course):  0 -> [1, 2],  1 -> [3],  2 -> [3],  3 -> []
Initial unmet indegrees:   [0, 1, 1, 2]
Initial available queue:   deque([0])      completed = 0

Step 1: pop 0  --> completed = 1
  relax 0->1: unmet[1]: 1 -> 0  (enqueue 1)
  relax 0->2: unmet[2]: 1 -> 0  (enqueue 2)
  unmet = [0, 0, 0, 2]   available = deque([1, 2])

Step 2: pop 1  --> completed = 2
  relax 1->3: unmet[3]: 2 -> 1  (still > 0, do NOT enqueue 3 yet!)
  unmet = [0, 0, 0, 1]   available = deque([2])

Step 3: pop 2  --> completed = 3
  relax 2->3: unmet[3]: 1 -> 0  (now 0 -> enqueue 3!)
  unmet = [0, 0, 0, 0]   available = deque([3])

Step 4: pop 3  --> completed = 4
  no dependents.         available = deque([])

End: completed (4) == numCourses (4)  -->  return True

Contrast with Example 2 (cycle): numCourses = 2, prerequisites = [[1,0],[0,1]]
  dependents = [[1], [0]],  unmet = [1, 1],  available = deque([])
  Loop never executes -> completed (0) != 2  -->  return False
```

---

## 7. Implementation Blueprint
1. **Initialize:** Allocate `dependents = [[] for _ in range(numCourses)]` and `unmet = [0] * numCourses`. For each `[course, prereq]` in `prerequisites`, append `course` to `dependents[prereq]` and increment `unmet[course]` by `1`.
2. **Seed the frontier:** Initialize a `deque` `available` with every course `c` in `0..numCourses - 1` where `unmet[c] == 0`. Set `completed = 0`.
3. **Main loop & transition:** While `available` is non-empty:
   - Pop `course` from the left and increment `completed`.
   - For each `following` in `dependents[course]`: decrement `unmet[following]`; if `unmet[following] == 0`, append `following` to `available`.
4. **Finalize:** Return `completed == numCourses`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `prerequisites = []` → every course has `unmet == 0`, all are enqueued immediately, returns `True`.
  - Disconnected components (e.g., courses `0, 1` form a valid chain while `2 <-> 3` form an isolated cycle) → Kahn's processes `0, 1` (`completed = 2`) and leaves `2, 3` untouched (`2 != 4` → `False`). With 3-state DFS, you **must** iterate over *every* course `0..numCourses-1`, not just course `0`.
  - Self-loop (`[0, 0]`) → `unmet[0] == 1`, never enqueued, returns `False` naturally.
- **Implementation traps:**
  - **Reversing `[course, prereq]`:** In `[a, b]`, `b` is the prerequisite and `a` is the dependent (`b -> a`, `unmet[a] += 1`). Reversing edge direction still detects cycles for Course Schedule I (reversing all edges preserves cycles), *but* breaks the ordering logic in Course Schedule II — build `prereq -> course` cleanly from the start!
  - **Enqueueing before `unmet[following] == 0`:** Only enqueue when `unmet` transitions to `0`; pushing on every decrement duplicates vertices in the queue and inflates `completed`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `210. Course Schedule II` | `run 210` | Direct extension of Kahn's algorithm: collect each dequeued course into an `order` list and return it (or `[]` if `len(order) != numCourses`). |
| `802. Find Eventual Safe States` | Not in repo | Uses the same directed-graph cycle detection (3-state DFS or Kahn's on reversed edges) to identify every node that cannot reach a cycle. |
| `2115. Find All Possible Recipes from Given Supplies` | Not in repo | Applies Kahn's algorithm on a string-keyed dependency graph where the initial zero-indegree frontier is the set of available `supplies`. |
| `269. Alien Dictionary` | Not in repo | Infers directed character-precedence edges from sorted words, then runs Kahn's topological sort to verify acyclicity and produce a valid alphabet order. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does a single `visited` set (2-state DFS) or Union-Find fail on a directed diamond DAG (`0 -> 1 -> 3`, `0 -> 2 -> 3`)?
2. In Kahn's algorithm, why is `completed == numCourses` both necessary and sufficient to prove there is no directed cycle?
3. For a prerequisite pair `[a, b]`, which node is the edge source, which node gets its `unmet` indegree incremented, and when does a dependent get added to the queue?

</details>
