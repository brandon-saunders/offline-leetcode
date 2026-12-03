# Solution: Maximum Subarray

## Baseline
- Use Kadane's algorithm to track `ending`, the maximum sum of any nonempty subarray ending at the current index, and `best`, the global maximum seen so far.
- Initialize both `ending` and `best` to `nums[0]` so all-negative arrays still select a valid nonempty subarray.
- For each subsequent element `nums[i]`, either start a fresh subarray at `nums[i]` or extend the previous one: `ending = max(nums[i], ending + nums[i])`.
- Update `best = max(best, ending)` at every step and return `best` after one pass.

## Complexity
**Time**: O(n)
- The array is scanned once from index `1` to `n - 1`, doing O(1) comparison and addition work per element.

```python
for i in range(1, len(nums)):                 # n - 1 iterations
    ending = max(nums[i], ending + nums[i])   # O(1) work
    best = max(best, ending)
```

**Space**: O(1)
- Only two scalar variables (`ending` and `best`) are stored regardless of input size.

```python
ending = best = nums[0]  # O(1) auxiliary state
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)
        best = nums[0]

        # Try every starting index and maintain a running sum to each endpoint
        for i in range(n):
            curr = 0
            for j in range(i, n):
                curr += nums[j]
                best = max(best, curr)

        return best

# Time:  O(n²) — checks all O(n²) contiguous subarrays with O(1) running sum updates
# Space: O(1)  — only tracks best and curr
```

</details>

<details>
<summary>Optimized: Kadane's Algorithm</summary>

```python
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        # Initialize from nums[0] so the answer is always a nonempty subarray
        ending = best = nums[0]

        for i in range(1, len(nums)):
            # Either start fresh at nums[i] or extend the best subarray ending at i - 1
            ending = max(nums[i], ending + nums[i])
            best = max(best, ending)

        return best

# Time:  O(n) — single linear pass over nums
# Space: O(1) — only stores ending and best
```

</details>

## Bonus
### Divide and Conquer
- Split the array at `mid` and recursively find the maximum subarray sum strictly inside the left half and strictly inside the right half.
- Compute the best subarray crossing `mid` by summing the maximum suffix ending at `mid` and the maximum prefix starting at `mid + 1`.
- Return the maximum of the left, right, and crossing sums at each recursion level.

**Time**: O(n log n) — splits in half across O(log n) levels, scanning O(n) elements per level
**Space**: O(log n) — recursion stack depth

<details>
<summary>Divide and Conquer</summary>

```python
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        def solve(left: int, right: int) -> int:
            if left == right:
                return nums[left]

            mid = (left + right) // 2
            left_best = solve(left, mid)
            right_best = solve(mid + 1, right)

            # Best subarray crossing the midpoint
            curr = 0
            left_suffix = float("-inf")
            for i in range(mid, left - 1, -1):
                curr += nums[i]
                left_suffix = max(left_suffix, curr)

            curr = 0
            right_prefix = float("-inf")
            for i in range(mid + 1, right + 1):
                curr += nums[i]
                right_prefix = max(right_prefix, curr)

            return max(left_best, right_best, left_suffix + right_prefix)

        return solve(0, len(nums) - 1)

# Time:  O(n log n) — splits in half across O(log n) levels, scanning O(n) elements per level
# Space: O(log n)   — recursion stack depth
```

</details>
