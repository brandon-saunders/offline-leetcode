# Solution: Trapping Rain Water

## Baseline
- Water trapped at any bar equals the smaller of the tallest bar to its left and right, minus its own height.
- Maintain `left` and `right` pointers at the array ends along with running maxima `left_wall` and `right_wall`.
- Always process the side with the smaller known wall because that wall is guaranteed to be the bottleneck for that position.
- Update that side's running maximum, add `wall - height[idx]` to the total volume, and move the pointer inward.

## Complexity
**Time**: O(n)
- Each iteration advances either `left` or `right` by one step until they cross.
- Every bar is visited exactly once with O(1) work per step, giving O(n) total time.

```python
while left <= right:          # runs exactly n iterations
    if left_wall <= right_wall:
        left += 1
    else:
        right -= 1
```

**Space**: O(1)
- Only five integer variables (`left`, `right`, `left_wall`, `right_wall`, `volume`) are maintained.

```python
left, right = 0, len(height) - 1  # O(1) pointers and wall trackers
left_wall = right_wall = volume = 0
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        volume = 0

        # For each bar, find the tallest bar on its left and on its right
        for i in range(n):
            left_max = max(height[:i + 1])
            right_max = max(height[i:])
            volume += min(left_max, right_max) - height[i]

        return volume

# Time:  O(n²) — scans left and right subarrays for each of the n bars
# Space: O(n)  — slicing creates temporary subarrays of length up to n
```

</details>

<details>
<summary>Optimized: Prefix and Suffix Maxima</summary>

```python
class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        if n == 0:
            return 0

        # Precompute tallest bar at or to the left of each index
        left_max = [0] * n
        left_max[0] = height[0]
        for i in range(1, n):
            left_max[i] = max(left_max[i - 1], height[i])

        # Precompute tallest bar at or to the right of each index
        right_max = [0] * n
        right_max[-1] = height[-1]
        for i in range(n - 2, -1, -1):
            right_max[i] = max(right_max[i + 1], height[i])

        return sum(min(left_max[i], right_max[i]) - height[i] for i in range(n))

# Time:  O(n) — three linear passes over height
# Space: O(n) — stores prefix and suffix maximum arrays
```

</details>

<details>
<summary>Optimized: Two Pointers</summary>

```python
class Solution:
    def trap(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        left_wall = right_wall = 0
        volume = 0

        while left <= right:
            # The smaller wall bounds the water level on its side
            if left_wall <= right_wall:
                left_wall = max(left_wall, height[left])
                volume += left_wall - height[left]
                left += 1
            else:
                right_wall = max(right_wall, height[right])
                volume += right_wall - height[right]
                right -= 1

        return volume

# Time:  O(n) — each bar is processed once as pointers move inward
# Space: O(1) — only scalar pointer and wall variables are stored
```

</details>
