# Solution: Container With Most Water

## Baseline
- Place two pointers at the widest possible container: `left = 0` and `right = len(height) - 1`.
- At each step, compute the area `(right - left) * min(height[left], height[right])` and update `best`.
- Move the pointer at the shorter line inward, because keeping the shorter line while decreasing width can never produce a larger area.
- If both heights are equal, advancing either pointer is valid.
- Repeat until `left` and `right` meet and return `best`.

## Complexity
**Time**: O(n)
- `left` only increments and `right` only decrements, so the `while` loop executes `n - 1` iterations.
- Each iteration performs O(1) arithmetic and comparison work.

```python
while left < right:                           # n - 1 iterations total
    best = max(best, (right - left) * min(height[left], height[right]))
    if height[left] <= height[right]:
        left += 1
    else:
        right -= 1
```

**Space**: O(1)
- Only three integer variables (`left`, `right`, `best`) are maintained throughout the scan.

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def maxArea(self, height: list[int]) -> int:
        best = 0
        n = len(height)

        # Check the water area formed by every pair of vertical lines
        for left in range(n):
            for right in range(left + 1, n):
                area = (right - left) * min(height[left], height[right])
                if area > best:
                    best = area

        return best

# Time:  O(n²) — evaluates all n(n - 1)/2 endpoint pairs
# Space: O(1)  — only stores the maximum area found
```

</details>

<details>
<summary>Optimized: Two Pointers</summary>

```python
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        best = 0

        while left < right:
            area = (right - left) * min(height[left], height[right])
            if area > best:
                best = area

            # Discard the shorter line since no narrower container with it can beat this area
            if height[left] <= height[right]:
                left += 1
            else:
                right -= 1

        return best

# Time:  O(n) — each pointer moves inward at most n times total
# Space: O(1) — only constant index and accumulator variables
```

</details>
