# Solution: House Robber

## Baseline
- At each house, you either skip it (keeping the best total up to the previous house) or rob it (adding its value to the best total from two houses back).
- This gives the recurrence `dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])`.
- Because each step depends only on the previous two totals, keep two rolling variables (`two_back` and `previous`), both initialized to `0`.
- Iterate through `nums`, setting `current = max(previous, two_back + value)` and shifting `(two_back, previous) = (previous, current)`.
- Return `previous` after processing all houses.

## Complexity
**Time**: O(n)
- The loop visits each of the `n` houses once.
- Each iteration performs one addition and one `max` comparison in O(1) time.

```python
for value in nums:                                # O(n) iterations
    current = max(previous, two_back + value)     # O(1) transition
    two_back, previous = previous, current
```

**Space**: O(1)
- Only two rolling integer variables (`two_back` and `previous`) are stored instead of a full DP array.

```python
two_back, previous = 0, 0  # O(1) rolling state
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)

        def dfs(i: int) -> int:
            if i >= n:
                return 0
            # Either skip house i or rob house i and jump to i + 2
            return max(dfs(i + 1), nums[i] + dfs(i + 2))

        return dfs(0)

# Time:  O(2^n) — each house branches into two recursive calls without memoization
# Space: O(n)   — maximum recursion stack depth is n
```

</details>

<details>
<summary>Optimized: Dynamic Programming (Tabulation)</summary>

```python
class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        # dp[k] = max loot from the first k houses
        dp = [0] * (n + 1)
        dp[1] = nums[0]

        for i in range(2, n + 1):
            dp[i] = max(dp[i - 1], dp[i - 2] + nums[i - 1])

        return dp[n]

# Time:  O(n) — fills n entries in a single pass
# Space: O(n) — stores the DP array of length n + 1
```

</details>

<details>
<summary>Optimized: Space-Optimized DP</summary>

```python
class Solution:
    def rob(self, nums: list[int]) -> int:
        # two_back = best up to i - 2, previous = best up to i - 1
        two_back, previous = 0, 0

        for value in nums:
            current = max(previous, two_back + value)
            two_back, previous = previous, current

        return previous

# Time:  O(n) — single linear pass over all houses
# Space: O(1) — only two rolling variables are stored
```

</details>
