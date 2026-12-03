# Solution: Largest Rectangle in Histogram

## Baseline
- Maintain a monotonic stack of `(start, height)` pairs with strictly increasing heights, where `start` is the earliest index that `height` can extend left to.
- Iterate through `heights` plus one virtual trailing bar of height `0` to flush all remaining bars at the end.
- Whenever the current bar is shorter than the stack top, pop taller bars and compute each popped bar's maximal area `prev_height * (i - left)`.
- Carry the earliest popped `left` index forward as the `start` for the current bar, since the shorter bar can extend across all popped taller bars.
- Push `(start, height)` when the stack is empty or strictly shorter than `height`, and return the maximum area seen.

## Complexity
**Time**: O(n)
- The loop runs `n + 1` times, once per bar plus the final zero sentinel.
- Each bar is pushed onto the stack at most once and popped at most once, so total inner-loop work is O(n).

```python
for i in range(len(heights) + 1):             # O(n) iterations
    while stack and stack[-1][1] > height:    # O(n) total pops across entire run
        left, prev_height = stack.pop()
```

**Space**: O(n)
- In the worst case (strictly increasing heights), all `n` bars remain on the stack until the final sentinel flushes them.

```python
stack = []  # Stores at most n (start, height) pairs
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        n = len(heights)
        best = 0

        # Fix the left boundary and expand the right boundary while tracking the min height
        for i in range(n):
            min_height = heights[i]
            for j in range(i, n):
                min_height = min(min_height, heights[j])
                best = max(best, min_height * (j - i + 1))

        return best

# Time:  O(n²) — checks all O(n²) subarrays while updating the running minimum in O(1)
# Space: O(1)  — only scalar variables are tracked
```

</details>

<details>
<summary>Optimized: Monotonic Stack</summary>

```python
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack = []  # Monotonic increasing stack of (earliest_start, height)
        best = 0

        # Include a virtual height-0 bar at the end to flush remaining entries
        for i in range(len(heights) + 1):
            height = heights[i] if i < len(heights) else 0
            start = i

            # Finalize all taller bars that cannot extend past index i
            while stack and stack[-1][1] > height:
                left, prev_height = stack.pop()
                best = max(best, prev_height * (i - left))
                start = left  # Current bar can extend back to the popped bar's start

            # Push only if strictly taller than the top; equal heights keep the earlier start
            if not stack or stack[-1][1] < height:
                stack.append((start, height))

        return best

# Time:  O(n) — each bar is pushed and popped at most once
# Space: O(n) — stack holds up to n entries in the worst case
```

</details>
