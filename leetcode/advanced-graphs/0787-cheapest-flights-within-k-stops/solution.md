# Solution: Cheapest Flights Within K Stops

## Baseline
- Use Bellman-Ford restricted to `k + 1` relaxation rounds, since at most `k` intermediate stops allow at most `k + 1` flights.
- Initialize `cost` to `inf` for all cities except `cost[src] = 0`.
- In each round, copy `cost` into `next_cost` and relax every flight `(u, v, price)` reading strictly from `cost[u]` and writing to `next_cost[v]`.
- Separating `cost` and `next_cost` prevents multi-hop updates from chaining within the same round.
- After `k + 1` rounds, return `cost[dst]` if finite, or `-1` otherwise.

## Complexity
**Time**: O((k + 1) · (V + E))
- Let `V = n` cities and `E = len(flights)` directed edges.
- Each of the `k + 1` rounds copies an array of length `V` and scans all `E` flights in O(V + E) time.

```python
for _ in range(k + 1):                 # k + 1 rounds
    next_cost = cost.copy()            # O(V) copy
    for u, v, price in flights:        # O(E) edge relaxations
        if cost[u] + price < next_cost[v]:
            next_cost[v] = cost[u] + price
    cost = next_cost
```

**Space**: O(V)
- Only two 1D arrays (`cost` and `next_cost`) of length `V` are stored, without building an adjacency list.

```python
cost = [float("inf")] * n  # O(V) distance array
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        adj = [[] for _ in range(n)]
        for u, v, price in flights:
            adj[u].append((v, price))

        best = float("inf")

        def dfs(city: int, stops_left: int, spent: int) -> None:
            nonlocal best
            if spent >= best:
                return
            if city == dst:
                best = spent
                return
            if stops_left < 0:
                return
            for nxt, price in adj[city]:
                dfs(nxt, stops_left - 1, spent + price)

        dfs(src, k, 0)
        return -1 if best == float("inf") else int(best)

# Time:  O(V^(k + 1)) — explores paths of length up to k + 1 without state memoization
# Space: O(V + E + k) — stores adjacency list and recursion stack of depth k + 1
```

</details>

<details>
<summary>Optimized: Level-by-Level BFS</summary>

```python
from collections import deque


class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        adj = [[] for _ in range(n)]
        for u, v, price in flights:
            adj[u].append((v, price))

        best = [float("inf")] * n
        best[src] = 0
        queue = deque([(src, 0)])
        stops = 0

        # Expand at most k + 1 flight levels
        while queue and stops <= k:
            for _ in range(len(queue)):
                u, spent = queue.popleft()
                for v, price in adj[u]:
                    if spent + price < best[v]:
                        best[v] = spent + price
                        queue.append((v, best[v]))
            stops += 1

        return -1 if best[dst] == float("inf") else int(best[dst])

# Time:  O((k + 1) · E) — each level relaxes edges from nodes whose cost improved
# Space: O(V + E)       — stores adjacency list, best costs, and BFS queue
```

</details>

<details>
<summary>Optimized: Bellman-Ford</summary>

```python
class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        cost = [float("inf")] * n
        cost[src] = 0

        # k intermediate stops permit at most k + 1 flights
        for _ in range(k + 1):
            next_cost = cost.copy()
            for u, v, price in flights:
                # Read from previous round's cost to prevent chaining multiple flights in one round
                if cost[u] + price < next_cost[v]:
                    next_cost[v] = cost[u] + price
            cost = next_cost

        return -1 if cost[dst] == float("inf") else int(cost[dst])

# Time:  O((k + 1) · (V + E)) — k + 1 rounds of O(V) array copy and O(E) edge scans
# Space: O(V)                 — stores only the previous and current round cost arrays
```

</details>
