# Solution: Insert Interval

## Baseline
- Because `intervals` is already sorted and non-overlapping, process it in a single linear pass divided into three phases.
- First, append all intervals that end strictly before `newInterval[0]` since they cannot overlap it.
- Next, merge every interval whose start is at most the current `end` by updating `start = min(start, interval[0])` and `end = max(end, interval[1])`.
- Append the merged `[start, end]` interval to the result.
- Finally, append all remaining intervals that start strictly after `end`.

## Complexity
**Time**: O(n)
- A single pointer `i` advances monotonically from `0` to `n` across the three `while` loops.
- Each interval is visited and processed in O(1) time, giving O(n) total time.

```python
while i < len(intervals) and intervals[i][1] < start:  # Phase 1: strictly before
    ...
while i < len(intervals) and intervals[i][0] <= end:   # Phase 2: overlapping
    ...
while i < len(intervals):                              # Phase 3: strictly after
    ...
```

**Space**: O(1)
- Only scalar tracking variables (`start`, `end`, `i`) are used aside from the returned output list.
- Including the output list `answer`, total space is O(n).

```python
start, end = newInterval  # O(1) auxiliary variables
i = 0
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        # Append the new interval, sort everything, and run standard merge intervals
        combined = sorted(intervals + [newInterval])
        merged = []

        for start, end in combined:
            if not merged or start > merged[-1][1]:
                merged.append([start, end])
            else:
                merged[-1][1] = max(merged[-1][1], end)

        return merged

# Time:  O(n log n) — ignores the existing sorted order and re-sorts all n + 1 intervals
# Space: O(n)       — stores the combined sorted list and output list
```

</details>

<details>
<summary>Optimized: Linear Scan (Three Phases)</summary>

```python
class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        start, end = newInterval
        answer = []
        i = 0
        n = len(intervals)

        # Phase 1: add all intervals ending strictly before newInterval starts
        while i < n and intervals[i][1] < start:
            answer.append(intervals[i][:])
            i += 1

        # Phase 2: merge all overlapping intervals into [start, end]
        while i < n and intervals[i][0] <= end:
            start = min(start, intervals[i][0])
            end = max(end, intervals[i][1])
            i += 1
        answer.append([start, end])

        # Phase 3: add all remaining intervals starting strictly after end
        while i < n:
            answer.append(intervals[i][:])
            i += 1

        return answer

# Time:  O(n) — each interval is visited once across the three loops
# Space: O(1) — constant auxiliary space (excluding the O(n) output list)
```

</details>
