# Solution: Find Median from Data Stream

## Baseline
- Partition the stream into two heaps: a max-heap `lower` (storing negated values) for the smaller half and a min-heap `upper` for the larger half.
- Maintain the invariant that every value in `lower` is at most every value in `upper`, and `len(lower)` equals `len(upper)` or `len(upper) + 1`.
- On `addNum`, push `-num` into `lower`, then pop the maximum of `lower` and push it into `upper` to preserve ordering.
- If `len(upper) > len(lower)`, pop the minimum of `upper` and push it back into `lower` to restore the size balance.
- On `findMedian`, return `-lower[0]` if `lower` has one extra element, or the average `(-lower[0] + upper[0]) / 2` otherwise.

## Complexity
**Time**: O(log n) for `addNum`, O(1) for `findMedian`
- Each `addNum` performs at most 3 heap pushes and 2 heap pops on heaps of size at most `n / 2`, taking O(log n) time.
- Each `findMedian` reads only the root of `lower` (and `upper` when even), taking O(1) time.

```python
heappush(self.lower, -num)                  # O(log n)
heappush(self.upper, -heappop(self.lower))  # O(log n)
if len(self.upper) > len(self.lower):
    heappush(self.lower, -heappop(self.upper))  # O(log n)
```

**Space**: O(n)
- Every inserted number is stored in either `lower` or `upper`, using O(n) total space across `n` insertions.

```python
self.lower = []  # max-heap (negated) holding ceil(n / 2) elements
self.upper = []  # min-heap holding floor(n / 2) elements
```

## Code
<details>
<summary>Brute Force</summary>

```python
class MedianFinder:
    def __init__(self):
        self.nums = []

    def addNum(self, num: int) -> None:
        self.nums.append(num)

    def findMedian(self) -> float:
        # Sort all numbers on every median query
        self.nums.sort()
        n = len(self.nums)
        mid = n // 2
        if n % 2 == 1:
            return float(self.nums[mid])
        return (self.nums[mid - 1] + self.nums[mid]) / 2

# Time:  O(1) for addNum, O(n log n) for findMedian — sorts the full list on each query
# Space: O(n) — stores all inserted numbers in a list
```

</details>

<details>
<summary>Optimized: Two Heaps</summary>

```python
from heapq import heappush, heappop

class MedianFinder:
    def __init__(self):
        self.lower = []  # max-heap (negated) for the smaller half
        self.upper = []  # min-heap for the larger half

    def addNum(self, num: int) -> None:
        # Push to lower, then move its largest element to upper to maintain value ordering
        heappush(self.lower, -num)
        heappush(self.upper, -heappop(self.lower))
        # Rebalance so lower has the same size as upper or one extra element
        if len(self.upper) > len(self.lower):
            heappush(self.lower, -heappop(self.upper))

    def findMedian(self) -> float:
        if len(self.lower) > len(self.upper):
            return float(-self.lower[0])
        return (-self.lower[0] + self.upper[0]) / 2

# Time:  O(log n) for addNum, O(1) for findMedian — constant number of heap ops per insert
# Space: O(n) — stores all n stream elements across the two heaps
```

</details>
