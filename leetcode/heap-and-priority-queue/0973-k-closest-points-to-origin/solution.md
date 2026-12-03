# Solution: K Closest Points to Origin

## Baseline
- Compare points by squared Euclidean distance `x * x + y * y` to avoid floating-point square roots.
- Maintain a max-heap of size at most `k` (using negated squared distances in Python's min-heap) storing `(-dist_sq, index)`.
- For each point, push it onto the heap and pop the farthest point whenever the heap size exceeds `k`.
- After scanning all points, return the `k` points referenced by the remaining heap entries.

## Complexity
**Time**: O(n log k)
- Each of the `n` points is pushed once and at most one point is popped per iteration on a heap of size at most `k + 1`.
- Each push or pop costs O(log k), giving O(n log k) total time.

```python
for idx, (x, y) in enumerate(points):        # O(n) iterations
    heappush(heap, (-(x * x + y * y), idx))  # O(log k)
    if len(heap) > k:
        heappop(heap)                        # O(log k)
```

**Space**: O(k)
- The heap holds at most `k + 1` tuples at any point during execution.

```python
heap = []  # O(k) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        # Sort all points by squared distance from the origin and take the first k
        return sorted(points, key=lambda p: p[0] * p[0] + p[1] * p[1])[:k]

# Time:  O(n log n) — sorts all n points
# Space: O(n)       — Python's Timsort uses O(n) auxiliary space
```

</details>

<details>
<summary>Optimized: Max-Heap of Size k</summary>

```python
from heapq import heappop, heappush


class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        heap = []
        for idx, (x, y) in enumerate(points):
            # Negate squared distance to simulate a max-heap
            heappush(heap, (-(x * x + y * y), idx))
            # Evict the farthest point when more than k candidates are stored
            if len(heap) > k:
                heappop(heap)

        return [points[idx] for _, idx in heap]

# Time:  O(n log k) — n heap pushes and at most n - k pops on a size-k heap
# Space: O(k)       — heap stores at most k candidate points
```

</details>

## Bonus
### Quickselect
- Partition `points` in place around a randomly chosen pivot's squared distance so all points with distance at most the pivot move to the left side.
- After each partition, compare the pivot's final index `store` against `k` and discard the half that cannot contain the `k`-th boundary.
- Stop once `store == k` (or the range collapses) and return `points[:k]`, since the `k` closest points need not be sorted.

**Time**: O(n) average, O(n²) worst case — each partition discards one side on average
**Space**: O(1) — partitions points in-place (excluding output slice)

<details>
<summary>Quickselect</summary>

```python
import random


class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        def dist_sq(p: list[int]) -> int:
            return p[0] * p[0] + p[1] * p[1]

        left, right = 0, len(points) - 1
        while left < right:
            # Partition around a random pivot to avoid worst-case O(n²) on sorted input
            pivot_idx = random.randint(left, right)
            pivot_dist = dist_sq(points[pivot_idx])
            points[pivot_idx], points[right] = points[right], points[pivot_idx]

            store = left
            for i in range(left, right):
                if dist_sq(points[i]) <= pivot_dist:
                    points[store], points[i] = points[i], points[store]
                    store += 1
            points[store], points[right] = points[right], points[store]

            # Narrow the search range to the side containing index k
            if store == k:
                break
            if store < k:
                left = store + 1
            else:
                right = store - 1

        return points[:k]

# Time:  O(n) average, O(n²) worst case — each partition discards one side on average
# Space: O(1) — partitions points in-place (excluding output slice)
```

</details>
