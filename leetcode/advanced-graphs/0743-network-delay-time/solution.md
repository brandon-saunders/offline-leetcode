# Solution: Network Delay Time

## Baseline
- Model the network as a directed weighted graph with adjacency lists mapping each node `u` to `(v, weight)` pairs.
- Run Dijkstra's algorithm from source node `k` using a min-heap of `(elapsed_time, node)` entries and a `distance` array initialized to `inf` (with `distance[k] = 0`).
- Pop the entry with the smallest `elapsed_time`, skip it if it is stale (`elapsed > distance[u]`), and relax all outgoing edges that strictly improve `distance[v]`.
- Because all edge weights are nonnegative, the first non-stale pop of each node settles its shortest-path arrival time.
- Return the maximum value in `distance[1:]`, or `-1` if any node remains unreachable (`inf`).

## Complexity
**Time**: O(V + E log E)
- Let `V = n` nodes and `E = len(times)` directed edges.
- Building the adjacency list and scanning `distance[1:]` takes O(V + E) time.
- Each edge can push at most one improved entry into the min-heap, yielding at most `E` heap pushes and pops at O(log E) each (equivalently O(V + E log V) since `E ≤ V²`).

```python
while heap:                            # At most E pushes/pops -> O(E log E)
    elapsed, u = heappop(heap)
    if elapsed != distance[u]:
        continue
    for v, w in outgoing[u]:           # Relax each outgoing edge once per settled node
        candidate = elapsed + w
        if candidate < distance[v]:
            distance[v] = candidate
            heappush(heap, (candidate, v))
```

**Space**: O(V + E)
- The adjacency list stores `V` lists and `E` edges, and `distance` stores `V + 1` entries.
- The min-heap can hold up to O(E) entries when lazy deletion leaves stale tuples in the heap.

```python
outgoing = [[] for _ in range(n + 1)]  # O(V + E) adjacency list
distance = [float("inf")] * (n + 1)    # O(V) shortest distances
heap = [(0, k)]                        # O(E) worst-case heap size
```

## Code
<details>
<summary>Brute Force: Bellman-Ford</summary>

```python
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        distance = [float("inf")] * (n + 1)
        distance[k] = 0

        # Relax all edges up to n - 1 times to propagate shortest paths
        for _ in range(n - 1):
            updated = False
            for u, v, w in times:
                if distance[u] + w < distance[v]:
                    distance[v] = distance[u] + w
                    updated = True
            if not updated:
                break

        result = max(distance[1:])
        return -1 if result == float("inf") else int(result)

# Time:  O(V · E) — relaxes all E edges up to V - 1 times
# Space: O(V)     — stores only the distance array
```

</details>

<details>
<summary>Optimized: Dijkstra's Algorithm</summary>

```python
from heapq import heappop, heappush


class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        outgoing = [[] for _ in range(n + 1)]
        for u, v, w in times:
            outgoing[u].append((v, w))

        distance = [float("inf")] * (n + 1)
        distance[k] = 0
        heap = [(0, k)]

        while heap:
            elapsed, u = heappop(heap)
            # Skip stale heap entries superseded by a shorter path
            if elapsed != distance[u]:
                continue
            for v, w in outgoing[u]:
                candidate = elapsed + w
                if candidate < distance[v]:
                    distance[v] = candidate
                    heappush(heap, (candidate, v))

        result = max(distance[1:])
        return -1 if result == float("inf") else int(result)

# Time:  O(V + E log E) — each edge triggers at most one heap push/pop
# Space: O(V + E)       — stores adjacency list, distance array, and heap
```

</details>
