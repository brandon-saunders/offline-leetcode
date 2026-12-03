# Solution: Minimum Interval to Include Each Query

## Baseline
- Sort `intervals` by start point and sort `queries` alongside their original indices so answers can be written back in place.
- Maintain a min-heap of `(size, right)` for all intervals that have already started (`left <= query`).
- For each query in ascending order, push every newly eligible interval into the heap.
- Pop expired intervals from the top of the heap while `right < query`, since they can never cover this or any larger query.
- If the heap is non-empty, record the top interval's `size` at the query's original index; otherwise leave it as `-1`.

## Complexity
**Time**: O(n log n + m log m)
- Let `n` be the number of intervals and `m` be the number of queries.
- Sorting intervals takes O(n log n) and sorting indexed queries takes O(m log m).
- Each interval is pushed onto and popped from the min-heap at most once in O(log n) time, adding O(n log n) total heap work.

```python
for value, original_index in sorted((v, i) for i, v in enumerate(queries)):  # O(m log m)
    while next_interval < len(ordered) and ordered[next_interval][0] <= value:
        heappush(candidates, (right - left + 1, right))  # O(n log n) total
    while candidates and candidates[0][1] < value:
        heappop(candidates)                              # O(n log n) total
```

**Space**: O(n + m)
- The sorted interval list and min-heap store up to `n` entries, and the sorted indexed queries store `m` entries (excluding the O(m) output array).

```python
ordered = sorted(intervals)  # O(n)
candidates = []              # O(n) max heap size
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def minInterval(self, intervals: list[list[int]], queries: list[int]) -> list[int]:
        answer = []

        # For each query, scan every interval to find the smallest containing one
        for q in queries:
            best = float("inf")
            for left, right in intervals:
                if left <= q <= right:
                    best = min(best, right - left + 1)
            answer.append(-1 if best == float("inf") else best)

        return answer

# Time:  O(n * m) — checks all n intervals for each of the m queries
# Space: O(1)     — constant auxiliary space (excluding output)
```

</details>

<details>
<summary>Optimized: Offline Sort + Min-Heap</summary>

```python
from heapq import heappop, heappush


class Solution:
    def minInterval(self, intervals: list[list[int]], queries: list[int]) -> list[int]:
        ordered = sorted(intervals)
        answer = [-1] * len(queries)
        candidates = []  # min-heap of (interval_size, right_endpoint)
        next_interval = 0

        # Process queries in ascending order while keeping their original indices
        for value, original_index in sorted((value, i) for i, value in enumerate(queries)):
            # Add all intervals whose left endpoint has been reached
            while next_interval < len(ordered) and ordered[next_interval][0] <= value:
                left, right = ordered[next_interval]
                heappush(candidates, (right - left + 1, right))
                next_interval += 1

            # Discard intervals at the top that ended before the current query
            while candidates and candidates[0][1] < value:
                heappop(candidates)

            if candidates:
                answer[original_index] = candidates[0][0]

        return answer

# Time:  O(n log n + m log m) — sorting intervals and queries plus at most one push/pop per interval
# Space: O(n + m)             — sorted intervals, indexed queries, and min-heap (excluding output)
```

</details>
