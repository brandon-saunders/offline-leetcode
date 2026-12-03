# Solution: Course Schedule

## Baseline
- Model each prerequisite `[course, prereq]` as a directed edge `prereq -> course` and track each course's indegree (number of unmet prerequisites).
- Enqueue all courses with indegree `0`, since they can be taken immediately.
- Repeatedly pop a course from the queue, increment a `completed` counter, and decrement the indegree of each dependent course.
- Whenever a dependent's indegree drops to `0`, push it onto the queue.
- Return `completed == numCourses`; any leftover courses must be stuck in a directed cycle.

## Complexity
**Time**: O(V + E)
- Building the adjacency list and indegree array processes all `V` courses and `E` prerequisites once.
- Each course is enqueued and dequeued at most once, and each directed edge is relaxed once when its source course is processed.

```python
while available:                                # each of V courses popped at most once
    course = available.popleft()
    for following in dependents[course]:        # each of E edges inspected at most once
        unmet[following] -= 1
```

**Space**: O(V + E)
- The adjacency list stores `V` lists containing `E` total edges.
- The `unmet` indegree array and BFS `available` queue each hold up to `V` entries.

```python
dependents = [[] for _ in range(numCourses)]    # O(V + E) adjacency list
unmet = [0] * numCourses                        # O(V) indegree counts
available = deque(...)                          # O(V) queue
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        dependents = [[] for _ in range(numCourses)]
        for course, prereq in prerequisites:
            dependents[prereq].append(course)

        # Check from each course whether a directed path leads back to itself
        for start in range(numCourses):
            visited = set()
            stack = list(dependents[start])
            while stack:
                node = stack.pop()
                if node == start:
                    return False  # Found a cycle containing start
                if node not in visited:
                    visited.add(node)
                    stack.extend(dependents[node])

        return True

# Time:  O(V * (V + E)) — runs a full DFS from each of the V courses
# Space: O(V + E)       — stores the adjacency list, visited set, and DFS stack
```

</details>

<details>
<summary>Optimized: DFS Cycle Detection</summary>

```python
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        dependents = [[] for _ in range(numCourses)]
        for course, prereq in prerequisites:
            dependents[prereq].append(course)

        # 0 = unvisited, 1 = visiting (on current recursion path), 2 = verified acyclic
        state = [0] * numCourses

        def has_cycle(node: int) -> bool:
            if state[node] == 1:
                return True   # Back-edge to an active ancestor indicates a cycle
            if state[node] == 2:
                return False  # Already verified to have no cycles

            state[node] = 1
            for nxt in dependents[node]:
                if has_cycle(nxt):
                    return True
            state[node] = 2
            return False

        return not any(has_cycle(c) for c in range(numCourses))

# Time:  O(V + E) — each course and directed edge is explored at most once
# Space: O(V + E) — adjacency list, state array, and O(V) recursion stack
```

</details>

<details>
<summary>Optimized: Kahn's Algorithm (BFS)</summary>

```python
from collections import deque


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        dependents = [[] for _ in range(numCourses)]
        unmet = [0] * numCourses

        # Build graph edges prereq -> course and count incoming prerequisites
        for course, prereq in prerequisites:
            dependents[prereq].append(course)
            unmet[course] += 1

        # Start with all courses that have no unmet prerequisites
        available = deque(c for c in range(numCourses) if unmet[c] == 0)
        completed = 0

        while available:
            course = available.popleft()
            completed += 1
            for following in dependents[course]:
                unmet[following] -= 1
                if unmet[following] == 0:
                    available.append(following)

        # All courses can be finished iff no cycle prevented any from reaching indegree 0
        return completed == numCourses

# Time:  O(V + E) — each vertex is dequeued once and each edge is processed once
# Space: O(V + E) — adjacency list, indegree array, and BFS queue
```

</details>
