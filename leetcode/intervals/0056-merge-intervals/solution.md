# Solution: Merge Intervals

## Baseline
- Sort all intervals in ascending order by their start time so any overlapping intervals appear consecutively.
- Maintain a `merged` list initialized with the first interval (or empty before the loop).
- For each `[start, end]`, if `merged` is empty or `start > merged[-1][1]`, append `[start, end]` as a new disjoint interval.
- Otherwise, the intervals overlap, so extend `merged[-1][1]` to `max(merged[-1][1], end)`.
- Return `merged` after scanning all sorted intervals once.

## Complexity
**Time**: O(n log n)
- Sorting the `n` intervals by start time takes O(n log n) time.
- The single linear pass to merge overlapping intervals performs O(1) work per interval, taking O(n) time.

```python
for start, end in sorted(intervals):  # O(n log n) sort + O(n) scan
    if not merged or start > merged[-1][1]:
        merged.append([start, end])
    else:
        merged[-1][1] = max(merged[-1][1], end)
```

**Space**: O(n)
- Creating a sorted copy (and Timsort's internal workspace) requires O(n) auxiliary space.
- The output list `merged` holds up to `n` disjoint intervals in the worst case.

```python
merged = []
for start, end in sorted(intervals):  # O(n) sorted copy
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        # Work on a copy so the input is not mutated
        current = [interval[:] for interval in intervals]
        changed = True

        # Repeatedly scan all pairs and merge any two overlapping intervals
        while changed:
            changed = False
            i = 0
            while i < len(current):
                j = i + 1
                while j < len(current):
                    if max(current[i][0], current[j][0]) <= min(current[i][1], current[j][1]):
                        current[i][0] = min(current[i][0], current[j][0])
                        current[i][1] = max(current[i][1], current[j][1])
                        current.pop(j)
                        changed = True
                    else:
                        j += 1
                i += 1

        return current

# Time:  O(n³) — up to O(n) passes, each checking O(n²) pairs of intervals
# Space: O(n)  — stores a copy of the intervals list
```

</details>

<details>
<summary>Optimized: Sort by Start Time</summary>

```python
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        merged = []

        # Sorting by start time ensures overlapping intervals are adjacent
        for start, end in sorted(intervals):
            if not merged or start > merged[-1][1]:
                # No overlap with the previous interval; start a new one
                merged.append([start, end])
            else:
                # Overlap found; extend the end of the last merged interval
                merged[-1][1] = max(merged[-1][1], end)

        return merged

# Time:  O(n log n) — dominated by sorting the n intervals, followed by an O(n) pass
# Space: O(n)       — O(n) auxiliary space for sorting (plus O(n) for the output list)
```

</details>
