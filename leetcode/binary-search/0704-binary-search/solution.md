# Solution: Binary Search

## Baseline
- Maintain an inclusive search interval `[left, right]` initialized to `[0, len(nums) - 1]`.
- Compute the midpoint `mid = (left + right) // 2` and compare `nums[mid]` with `target`.
- If `nums[mid] == target`, return `mid` immediately.
- If `nums[mid] < target`, discard the left half by setting `left = mid + 1`; otherwise discard the right half by setting `right = mid - 1`.
- If the loop ends with `left > right`, `target` is absent so return `-1`.

## Complexity
**Time**: O(log n)
- Each iteration compares `nums[mid]` with `target` in O(1) time and eliminates at least half of the remaining elements.
- Halving `n` elements until the interval is empty takes at most O(log n) iterations.

```python
while left <= right:             # O(log n) iterations
    mid = (left + right) // 2
    if nums[mid] == target:
        return mid
    if nums[mid] < target:
        left = mid + 1
    else:
        right = mid - 1
```

**Space**: O(1)
- Only three integer pointers (`left`, `right`, `mid`) are stored during the search.

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # Linearly scan each element until target is found
        for i, val in enumerate(nums):
            if val == target:
                return i
        return -1

# Time:  O(n) — checks up to every element in the array
# Space: O(1) — uses only constant loop variables
```

</details>

<details>
<summary>Optimized: Binary Search</summary>

```python
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            # Target must lie strictly to the right of mid
            if nums[mid] < target:
                left = mid + 1
            # Target must lie strictly to the left of mid
            else:
                right = mid - 1

        return -1

# Time:  O(log n) — halves the search interval on every comparison
# Space: O(1)     — uses only left, right, and mid pointers
```

</details>
