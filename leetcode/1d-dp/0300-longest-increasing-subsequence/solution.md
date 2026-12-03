# Solution: Longest Increasing Subsequence

## Baseline
- Maintain an array `tails` where `tails[k]` is the smallest possible ending value of a strictly increasing subsequence of length `k + 1`.
- Because `tails` is always strictly increasing, use binary search (`bisect_left`) for each number `x` in `nums` to find the first index where `tails[idx] >= x`.
- If `idx == len(tails)`, append `x` to extend the longest subsequence length by one.
- Otherwise, replace `tails[idx]` with `x` to keep the tail as small as possible for future extensions.
- Return `len(tails)` once all elements have been processed.

## Complexity
**Time**: O(n log n)
- We iterate through all `n` elements of `nums` once.
- For each element, `bisect_left` performs a binary search on `tails` (length at most `n`) in O(log n) time.
- Updating or appending to `tails` takes O(1) amortized time, yielding O(n log n) overall.

```python
for num in nums:                      # O(n) elements
    idx = bisect_left(tails, num)     # O(log n) binary search
    if idx == len(tails):
        tails.append(num)
    else:
        tails[idx] = num
```

**Space**: O(n)
- The `tails` list can grow up to length `n` when `nums` is strictly increasing.

```python
tails = []  # O(n) worst-case length
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)

        def dfs(idx: int, prev_idx: int) -> int:
            if idx == n:
                return 0
            # Option 1: skip nums[idx]
            best = dfs(idx + 1, prev_idx)
            # Option 2: take nums[idx] if it strictly increases the subsequence
            if prev_idx == -1 or nums[idx] > nums[prev_idx]:
                best = max(best, 1 + dfs(idx + 1, idx))
            return best

        return dfs(0, -1)

# Time:  O(2^n) — each element can be either included or skipped
# Space: O(n)   — recursion stack depth up to n
```

</details>

<details>
<summary>Optimized: Dynamic Programming</summary>

```python
class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)
        # dp[i] = length of the longest increasing subsequence ending at index i
        dp = [1] * n

        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)

# Time:  O(n²) — checks all pairs (j, i) with j < i
# Space: O(n)  — stores the dp array of length n
```

</details>

<details>
<summary>Optimized: Binary Search (Patience Sorting)</summary>

```python
from bisect import bisect_left


class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        # tails[k] = smallest tail of any strictly increasing subsequence of length k + 1
        tails = []

        for num in nums:
            # Find the first tail >= num
            idx = bisect_left(tails, num)
            if idx == len(tails):
                tails.append(num)
            else:
                tails[idx] = num

        return len(tails)

# Time:  O(n log n) — n iterations, each performing an O(log n) binary search
# Space: O(n)       — tails array stores up to n elements
```

</details>
