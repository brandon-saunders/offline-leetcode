# Solution: Search in Rotated Sorted Array

## Baseline
- Maintain an inclusive binary-search window `[left, right]` and check `nums[mid] == target` first.
- Because a rotated array has at most one rotation drop, at least one half around `mid` is always strictly sorted.
- Check whether `nums[left] <= nums[mid]` to determine if the left half is sorted; otherwise the right half is sorted.
- Keep the sorted half if `target` falls within its value range; otherwise discard it and search the other half.
- Return `-1` if the window becomes empty without finding `target`.

## Complexity
**Time**: O(log n)
- Each iteration checks `mid`, identifies the sorted half in O(1) time, and eliminates at least half of the remaining elements.

```python
while left <= right:             # O(log n) iterations
    mid = (left + right) // 2
    if nums[mid] == target:
        return mid
```

**Space**: O(1)
- Only three integer indices (`left`, `right`, `mid`) are maintained in place.

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # Scan every element until target is found
        for i, num in enumerate(nums):
            if num == target:
                return i
        return -1

# Time:  O(n) — checks up to all n elements linearly
# Space: O(1) — uses only loop variables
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

            # Determine which half is strictly sorted
            if nums[left] <= nums[mid]:
                # Left half is sorted; check if target lies within it
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                # Right half is sorted; check if target lies within it
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1

# Time:  O(log n) — halves the search interval on every iteration
# Space: O(1) — uses only constant pointer variables
```

</details>
