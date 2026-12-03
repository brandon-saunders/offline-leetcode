# Solution: Reconstruct Itinerary

## Baseline
- Build an adjacency list mapping each departure airport to its list of destinations.
- Sort each destination list in reverse lexicographical order so `pop()` removes the smallest destination in O(1) time.
- Run Hierholzer's algorithm iteratively using a stack initialized with `["JFK"]`.
- While the airport on top of the stack still has unused outgoing tickets, pop its smallest destination and push it onto the stack; otherwise, pop the airport into `reverse_route`.
- Reverse `reverse_route` at the end so dead-end suffixes appear last and every ticket is used in the lexicographically smallest Eulerian trail.

## Complexity
**Time**: O(E log E)
- Let `E` be the number of tickets (`len(tickets)`).
- Sorting the outgoing destination lists costs O(E log E) in the worst case when most tickets share the same origin.
- Each ticket is pushed and popped once during Hierholzer's traversal, taking O(E) time.

```python
for destinations in outgoing.values():
    destinations.sort(reverse=True)   # O(E log E) total sorting

while stack:                          # O(E) total pushes and pops
    airport = stack[-1]
    if outgoing.get(airport):
        stack.append(outgoing[airport].pop())
    else:
        reverse_route.append(stack.pop())
```

**Space**: O(E)
- The adjacency list stores all `E` directed tickets.
- Both `stack` and `reverse_route` grow to at most `E + 1` airports.

```python
outgoing = {}       # O(E) ticket storage
stack = ["JFK"]     # O(E) traversal stack
reverse_route = []  # O(E) post-order itinerary
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        # Build sorted adjacency lists so backtracking tries lexical order first
        outgoing: dict[str, list[str]] = {}
        for origin, destination in tickets:
            outgoing.setdefault(origin, []).append(destination)
        for destinations in outgoing.values():
            destinations.sort()

        used = {origin: [False] * len(dests) for origin, dests in outgoing.items()}
        route = ["JFK"]
        target_len = len(tickets) + 1

        def backtrack(airport: str) -> bool:
            if len(route) == target_len:
                return True
            dests = outgoing.get(airport, [])
            for i, nxt in enumerate(dests):
                if used[airport][i]:
                    continue
                # Skip duplicate unused tickets from the same airport at this step
                if i > 0 and dests[i] == dests[i - 1] and not used[airport][i - 1]:
                    continue
                used[airport][i] = True
                route.append(nxt)
                if backtrack(nxt):
                    return True
                route.pop()
                used[airport][i] = False
            return False

        backtrack("JFK")
        return route

# Time:  O(E^d) — exponential backtracking in the worst case when dead ends cause retries
# Space: O(E)   — stores adjacency lists, used flags, and O(E) recursion stack
```

</details>

<details>
<summary>Optimized: Hierholzer's Algorithm</summary>

```python
class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        outgoing: dict[str, list[str]] = {}
        for origin, destination in tickets:
            outgoing.setdefault(origin, []).append(destination)

        # Sort in reverse so pop() always returns the lexicographically smallest destination
        for destinations in outgoing.values():
            destinations.sort(reverse=True)

        stack = ["JFK"]
        reverse_route = []

        while stack:
            airport = stack[-1]
            if outgoing.get(airport):
                # Consume the smallest unused ticket from this airport
                stack.append(outgoing[airport].pop())
            else:
                # No outgoing tickets remain; finalize this airport in reverse order
                reverse_route.append(stack.pop())

        return reverse_route[::-1]

# Time:  O(E log E) — sorting destination lists dominates the O(E) Eulerian trail walk
# Space: O(E)       — stores adjacency lists, stack, and reversed itinerary
```

</details>
