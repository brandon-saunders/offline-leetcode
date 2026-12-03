# Solution: Find Minimum in Rotated Sorted Array

## Baseline
- Maintain an inclusive binary-search window `[left, right]` that always contains the minimum element.
- Compare `nums[mid]` against `nums[right]` to determine which side holds the rotation drop.
- If `nums[mid] > nums[right]`, the minimum lies strictly to the right of `mid`, so set `left = mid + 1`.
- Otherwise, `nums[mid] < nums[right]` means `mid` itself could be the minimum, so set `right = mid`.
- Stop when `left == right` and return `nums[left]`.

## Complexity
**Time**: O(log n)
- Every iteration compares `nums[mid]` with `nums[right]` in O(1) time and halves the `[left, right]` search interval.

```python
while left < right:              # O(log n) iterations
    mid = (left + right) // 2
    if nums[mid] > nums[right]:
        left = mid + 1
    else:
        right = mid
```

**Space**: O(1)
- Only scalar pointer variables (`left`, `right`, `mid`) are used.

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def findMin(self, nums: list[int]) -> int:
        # Scan the array to track the smallest value seen
        minimum = nums[0]
        for num in nums:
            if num < minimum:
                minimum = num
        return minimum

# Time:  O(n) — inspects every element once
# Space: O(1) — stores only the running minimum
```

</details>

<details>
<summary>Optimized: Binary Search</summary>

```python
class Solution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                # Rotation drop is strictly to the right of mid
                left = mid + 1
            else:
                # Minimum is at mid or to its left
                right = mid

        return nums[left]

# Time:  O(log n) — halves the candidate range on each iteration
# Space: O(1) — uses only constant pointer variables
```

</details>
