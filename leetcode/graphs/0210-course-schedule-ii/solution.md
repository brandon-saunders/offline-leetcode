# Solution: Course Schedule II

## Baseline
- Build a directed graph with edges `prereq -> course` and an array counting each course's unmet prerequisites (indegree).
- Enqueue all courses with indegree `0` as the initial set of available courses.
- Repeatedly pop a course, append it to `order`, and decrement the indegree of each course that depends on it.
- Enqueue any dependent course as soon as its indegree reaches `0`.
- Return `order` if it contains all `numCourses` courses; otherwise a cycle exists, so return `[]`.

## Complexity
**Time**: O(V + E)
- Building the adjacency list and indegree array visits all `V` courses and `E` prerequisite pairs once.
- Each course enters and leaves the queue at most once, and each edge is traversed once when decrementing indegrees.

```python
while queue:                                # at most V iterations
    course = queue.popleft()
    order.append(course)
    for dependent in following[course]:     # E total iterations across the whole loop
        needed[dependent] -= 1
```

**Space**: O(V + E)
- The adjacency list stores `V` lists and `E` edges.
- The `needed` indegree array, `queue`, and `order` output list each use up to O(V) space.

```python
following = [[] for _ in range(numCourses)]  # O(V + E) adjacency list
needed = [0] * numCourses                    # O(V) indegrees
queue = deque(...)                           # O(V) queue
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        following = [[] for _ in range(numCourses)]
        needed = [0] * numCourses
        for course, prereq in prerequisites:
            following[prereq].append(course)
            needed[course] += 1

        taken = [False] * numCourses
        order = []

        # Repeatedly scan all courses to pick any untaken course with 0 unmet prerequisites
        for _ in range(numCourses):
            chosen = -1
            for c in range(numCourses):
                if not taken[c] and needed[c] == 0:
                    chosen = c
                    break
            if chosen == -1:
                return []  # No available course means a cycle blocks the remaining courses

            taken[chosen] = True
            order.append(chosen)
            for dependent in following[chosen]:
                needed[dependent] -= 1

        return order

# Time:  O(V² + E) — scans up to V courses in each of V rounds, plus O(E) edge updates
# Space: O(V + E)  — stores adjacency list, indegrees, taken flags, and output order
```

</details>

<details>
<summary>Optimized: DFS Postorder</summary>

```python
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        following = [[] for _ in range(numCourses)]
        for course, prereq in prerequisites:
            following[prereq].append(course)

        # 0 = unvisited, 1 = visiting (on stack), 2 = completed
        state = [0] * numCourses
        order = []

        def dfs(node: int) -> bool:
            if state[node] == 1:
                return False  # Cycle detected
            if state[node] == 2:
                return True

            state[node] = 1
            for dependent in following[node]:
                if not dfs(dependent):
                    return False
            state[node] = 2
            order.append(node)  # Append after all dependents finish
            return True

        for course in range(numCourses):
            if state[course] == 0 and not dfs(course):
                return []

        # Reversing postorder places prerequisites before their dependents
        order.reverse()
        return order

# Time:  O(V + E) — visits each course and edge once, then reverses order in O(V)
# Space: O(V + E) — adjacency list, state array, output list, and O(V) recursion stack
```

</details>

<details>
<summary>Optimized: Kahn's Algorithm (BFS)</summary>

```python
from collections import deque


class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        following = [[] for _ in range(numCourses)]
        needed = [0] * numCourses

        # Build directed edges prereq -> course and track indegrees
        for course, prereq in prerequisites:
            following[prereq].append(course)
            needed[course] += 1

        # Enqueue all courses with no unmet prerequisites
        queue = deque(c for c in range(numCourses) if needed[c] == 0)
        order = []

        while queue:
            course = queue.popleft()
            order.append(course)
            for dependent in following[course]:
                needed[dependent] -= 1
                if needed[dependent] == 0:
                    queue.append(dependent)

        return order if len(order) == numCourses else []

# Time:  O(V + E) — each course is enqueued once and each edge is relaxed once
# Space: O(V + E) — adjacency list, indegree array, queue, and output order
```

</details>
