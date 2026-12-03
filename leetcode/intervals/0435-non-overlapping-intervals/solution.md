# Solution: Non-overlapping Intervals

## Baseline
- Minimizing the number of removed intervals is equivalent to maximizing the number of non-overlapping intervals kept.
- Sort all intervals in ascending order by their end time so intervals that finish earliest are considered first.
- Track `last_end` (initialized to `-inf`) and `kept` (initialized to `0`).
- For each `[start, end]`, if `start >= last_end`, keep it by incrementing `kept` and updating `last_end = end`.
- Return `len(intervals) - kept` as the minimum number of intervals to erase.

## Complexity
**Time**: O(n log n)
- Sorting the `n` intervals by end time takes O(n log n) time.
- The greedy scan visits each interval once with O(1) work per step, taking O(n) time.

```python
for start, end in sorted(intervals, key=lambda interval: interval[1]):  # O(n log n)
    if start >= last_end:                                               # O(1) per interval
        kept += 1
        last_end = end
```

**Space**: O(n)
- `sorted(...)` allocates a sorted copy of length `n` (and Timsort uses up to O(n) auxiliary space).
- The greedy scan itself uses only O(1) extra space for `last_end` and `kept`.

```python
sorted(intervals, key=lambda interval: interval[1])  # O(n) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        # Sort by start time so compatible choices always move forward
        ordered = sorted(intervals)
        n = len(ordered)

        def max_kept(idx: int, last_end: float) -> int:
            if idx == n:
                return 0
            # Option 1: skip the current interval
            best = max_kept(idx + 1, last_end)
            # Option 2: keep the current interval if it does not overlap
            if ordered[idx][0] >= last_end:
                best = max(best, 1 + max_kept(idx + 1, ordered[idx][1]))
            return best

        return n - max_kept(0, float("-inf"))

# Time:  O(2^n) — explores up to two choices (keep or skip) for each interval
# Space: O(n)   — recursion stack depth and sorted copy of length n
```

</details>

<details>
<summary>Optimized: Greedy (Sort by End Time)</summary>

```python
class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        last_end = float("-inf")
        kept = 0

        # Greedily keep intervals with the earliest end time to leave maximum room for later ones
        for start, end in sorted(intervals, key=lambda interval: interval[1]):
            if start >= last_end:
                kept += 1
                last_end = end

        return len(intervals) - kept

# Time:  O(n log n) — sorting by end time takes O(n log n), followed by an O(n) scan
# Space: O(n)       — stores the sorted copy of intervals (O(1) extra for the scan)
```

</details>
