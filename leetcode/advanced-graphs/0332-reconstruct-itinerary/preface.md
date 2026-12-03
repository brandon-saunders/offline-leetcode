# Preface: 332. Reconstruct Itinerary

> **Topic:** `advanced-graphs` · **Difficulty:** Hard · **Core Pattern:** Hierholzer's Algorithm (Eulerian Trail)

---

## 1. Prerequisites & Core Concepts

### Eulerian Trail & Hierholzer's Algorithm
- **What it is:** An **Eulerian trail** in a directed multigraph is a path that traverses every directed **edge** (ticket) exactly once (vertices/airports may be visited multiple times). **Hierholzer's algorithm** finds an Eulerian trail in linear time in the number of edges by greedily walking forward along unused edges and recording vertices in **reverse post-order** when they run out of outgoing edges.
- **How it works:** In any graph guaranteed to have an Eulerian trail starting at `"JFK"`, at most one vertex (the final destination) has `out-degree < in-degree`; every other vertex has balanced intermediate detours (cycles) that return to it. If you walk greedily from `"JFK"` and hit a dead end (no unused outgoing edges left), that vertex *must* be the end of the remaining suffix of the itinerary. Popping stuck vertices onto a `reverse_route` list and continuing to drain any remaining cycles from earlier vertices on the stack automatically splices every cycle in before the dead-end suffix.
- **Key operations & costs:**
  - Build adjacency lists for `E` tickets: `O(E)` time, `O(E)` space.
  - Sort each airport's destination list in reverse lexicographical order: `O(E log E)` time total.
  - Pop smallest unused ticket from the back of a list: `O(1)` time per edge.
  - Iterative stack walk + final slice reversal: `O(E)` time, `O(E)` space.
  - Total complexity: `O(E log E)` time, `O(E)` space.
- **Python toolkit:**
  - Uses Python built-ins only (`dict`, `list`) — no stdlib imports required.
  - `outgoing.setdefault(origin, []).append(destination)` initializes missing adjacency lists concisely.
  - `destinations.sort(reverse=True)` places the lexicographically smallest destination at the **end** of the list so `destinations.pop()` consumes it in `O(1)` time (avoiding `O(E)` front pops or heap overhead).
  - `reverse_route[::-1]` reverses the post-order trail cleanly at the end.

---

## 2. Problem Reframing
- **In plain English:** Given a multiset of one-way flight tickets, build a continuous flight sequence starting at `"JFK"` that uses every single ticket exactly once. When multiple valid itineraries exist, return the lexicographically smallest one.
- **Input → Output:** `tickets: list[list[str]]` (directed edges `[departure, arrival]`, duplicates allowed) → `list[str]` of length `len(tickets) + 1` starting with `"JFK"` representing the lexicographically smallest Eulerian trail (a valid itinerary is guaranteed to exist).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "uses every ticket exactly once", "beginning at `JFK`" | Classic **Eulerian trail** in a directed multigraph — edge-covering path, not vertex-covering path. |
| "Repeated identical entries are separate tickets" | Multigraph: store outgoing edges in a **list** (preserving multiplicity), never deduplicate into a `set`. |
| "return the lexicographically smallest sequence" | Always pick the lexicographically smallest unused outgoing edge next (sort destination lists in reverse and `pop()`). |
| `1 <= len(tickets) <= 300`, guaranteed valid itinerary | Up to `300` edges is too large for exponential backtracking on dense cycle graphs, but trivial for `O(E log E)` Hierholzer's algorithm. |

**What this rules out:**
- **Plain greedy traversal (recording airports on entry):** Entering the lexicographically smallest neighbor can drop you into the unique dead-end airport before you have exhausted cycles attached to earlier hubs.
- **Naive DFS backtracking:** Retrying edges after hitting dead ends can take exponential `O(E^d)` time when duplicate tickets or many small cycles exist at hubs.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (Greedy forward recording):** Start at `"JFK"`, repeatedly pick the lexicographically smallest unused outgoing flight, and append each airport to `route` as soon as you visit it.
  - **Counterexample:** `tickets = [["JFK", "KUL"], ["JFK", "NRT"], ["NRT", "JFK"]]`.
  - From `"JFK"`, `"KUL" < "NRT"`, so greedy flies `JFK -> KUL`. `"KUL"` has no outgoing flights, leaving `["JFK", "NRT"]` and `["NRT", "JFK"]` stranded!
  - The only valid itinerary must take the `JFK -> NRT -> JFK` loop *first* and save `JFK -> KUL` for last: `["JFK", "NRT", "JFK", "KUL"]`.
- **Second instinct (Backtracking DFS):** Try destinations in sorted order and undo choices upon hitting a dead end.
  - **Bottleneck:** On inputs with many overlapping cycles leading into a single dead end (up to `300` tickets), backtracking explores an exponential number of dead-end permutations before finally deferring the trap edge.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Don't commit an airport to the itinerary when you *arrive* at it — commit it when it has **no unused outgoing tickets left**, and build the itinerary **backwards**. A premature dead end like `"KUL"` gets stuck immediately, pops onto `reverse_route` first (locking it at the very *end* of the final answer), and lets the stack backtrack to `"JFK"` to exhaust the `"NRT"` cycle in `O(1)` time without ever undoing an edge!
- **State / Invariant:**
  - `outgoing[airport]` holds all remaining unused outgoing tickets from `airport`, sorted in **descending** lexicographical order so the last element is always the smallest available destination.
  - `stack` holds the current active walk from `"JFK"`. Every vertex strictly below `stack[-1]` was reached by consuming an edge from the vertex immediately beneath it.
  - `reverse_route` stores airports in reverse order of their final position in the Eulerian trail; every edge leaving an airport already placed in `reverse_route` has been consumed.
- **Transition / Progression:** Look at `airport = stack[-1]`. If `outgoing.get(airport)` is non-empty, greedily consume its lexicographically smallest destination (`pop()`) and push it onto `stack`. Otherwise, `airport` is completely exhausted — pop it from `stack` and append it to `reverse_route`. Because every valid Eulerian trail has at most one dead-end path and all other branches are cycles, always taking the smallest edge guarantees the final reversed trail is lexicographically minimal.

---

## 6. Visual Dry Run
Tracing the dead-end trap: `tickets = [["JFK", "KUL"], ["JFK", "NRT"], ["NRT", "JFK"]]`

```text
Reversed adjacency lists (pop() takes the LAST element = smallest):
  JFK: ["NRT", "KUL"]
  NRT: ["JFK"]
  KUL: []
```

| Step | Top of `stack` | Action | `stack` (after) | `reverse_route` |
| --- | --- | --- | --- | --- |
| Init | `JFK` | Start at `"JFK"` | `["JFK"]` | `[]` |
| 1 | `JFK` | Pop smallest `"KUL"` from `outgoing["JFK"]` | `["JFK", "KUL"]` | `[]` |
| 2 | `KUL` | **Dead end!** No outgoing edges → pop to `reverse_route` | `["JFK"]` | `["KUL"]` |
| 3 | `JFK` | Resume at `JFK`, pop `"NRT"` | `["JFK", "NRT"]` | `["KUL"]` |
| 4 | `NRT` | Pop `"JFK"` | `["JFK", "NRT", "JFK"]` | `["KUL"]` |
| 5 | `JFK` | No outgoing edges → pop to `reverse_route` | `["JFK", "NRT"]` | `["KUL", "JFK"]` |
| 6 | `NRT` | No outgoing edges → pop to `reverse_route` | `["JFK"]` | `["KUL", "JFK", "NRT"]` |
| 7 | `JFK` | No outgoing edges → pop to `reverse_route` | `[]` | `["KUL", "JFK", "NRT", "JFK"]` |

**Finalize:** `reverse_route[::-1]` → `["JFK", "NRT", "JFK", "KUL"]`. Notice how `"KUL"` was automatically placed at the end while the cycle `JFK -> NRT -> JFK` was spliced before it. *(On Example 2, the same loop drains `JFK -> ATL -> JFK -> SFO -> ATL -> SFO` in one clean pass.)*

---

## 7. Implementation Blueprint
1. **Initialize:** Build a dictionary `outgoing` mapping each `origin` to a list of its `destination` strings. Sort every destination list in **reverse** lexicographical order (`reverse=True`) so the lexicographically smallest destination sits at the tail.
2. **Main Loop (Iterative Hierholzer):** Initialize `stack = ["JFK"]` and `reverse_route = []`. Loop while `stack` is non-empty:
   - Peek at `airport = stack[-1]`.
3. **Update / Transition:**
   - If `outgoing.get(airport)` is non-empty: pop the last destination from `outgoing[airport]` and push it onto `stack`.
   - Else (all outgoing flights from `airport` have been used): pop `airport` from `stack` and append it to `reverse_route`.
4. **Finalize:** Return `reverse_route[::-1]`, which has length `len(tickets) + 1` and begins at `"JFK"`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single ticket (`[["JFK", "SFO"]]`): produces `["JFK", "SFO"]`.
  - Duplicate tickets (e.g., two `["JFK", "ATL"]` tickets): both must remain in `outgoing["JFK"]` and be consumed separately.
  - Destination airport with zero outgoing flights (like `"KUL"` or `"SJC"`): will not exist as a key in `outgoing`, so always access with `outgoing.get(airport)`.
- **Implementation traps:**
  - **Sorting in ascending order and calling `pop(0)`:** Still correct, but degrades popping to `O(E)` per edge (`O(E²)` total); sorting with `reverse=True` keeps `pop()` at `O(1)`.
  - **Using a `set` instead of a `list` for destinations:** Silently deletes duplicate tickets and returns a truncated itinerary.
  - **Appending on push instead of on pop (pre-order vs. post-order):** Breaks immediately on any dead-end branch like `JFK -> KUL`.
  - **Forgetting to reverse `reverse_route`:** Returns the itinerary from destination back to `"JFK"`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `269. Alien Dictionary` | Not in repo | Also builds a directed graph and uses reverse post-order DFS to produce an ordering, but visits vertices once in a DAG rather than edges once in a cyclic multigraph. |
| `207. Course Schedule` | `run 207` | Directed graph traversal where cycles invalidate the graph, whereas Eulerian trails rely on traversing and splicing cycles back into the path. |
| `79. Word Search` | `run 79` | Classic backtracking path search where vertices cannot repeat; contrasts with why Hierholzer avoids backtracking for edge-covering trails. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does recording an airport only when its outgoing list becomes empty (and reversing at the end) handle premature dead ends without backtracking?
2. Why do we sort each airport's destination list in **reverse** lexicographical order before running the stack loop?
3. What happens if you store outgoing destinations in a `set` instead of a `list` on an input with repeated identical tickets?

</details>
