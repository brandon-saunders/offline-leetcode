# Solution: Target Sum

## Baseline
- Partition `nums` into a `+` subset summing to `P` and a `-` subset summing to `S - P`, where `S = sum(nums)`.
- Since `P - (S - P) = target`, the problem reduces to counting subsets whose sum equals `goal = (S + target) // 2`.
- Return `0` immediately if `abs(target) > S` or `(S + target)` is odd.
- Maintain a 1D DP array `ways[t]` counting subsets summing to `t`, initialized with `ways[0] = 1`.
- For each number `value` in `nums`, update `ways[t] += ways[t - value]` iterating `t` **downward** from `goal` to `value` so each element is used at most once.

## Complexity
**Time**: O(n · S)
- Let `n = len(nums)` and `S = sum(nums)`, so `goal = (S + target) // 2 <= S`.
- For each of the `n` numbers, the inner loop performs O(1) work across up to `goal + 1` subtotals, giving O(n · S) total time.

```python
for value in nums:                           # O(n) elements
    for subtotal in range(goal, value - 1, -1):  # O(S) subtotals
        ways[subtotal] += ways[subtotal - value]
```

**Space**: O(S)
- Only a single 1D array `ways` of size `goal + 1 <= S + 1` is allocated.

```python
ways = [0] * (goal + 1)  # O(S) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        # Try both + and - signs at every index
        def dfs(idx: int, total: int) -> int:
            if idx == len(nums):
                return 1 if total == target else 0
            return dfs(idx + 1, total + nums[idx]) + dfs(idx + 1, total - nums[idx])

        return dfs(0, 0)

# Time:  O(2^n) — explores two sign choices for each of the n numbers
# Space: O(n)   — recursion stack depth is n
```

</details>

<details>
<summary>Optimized: Top-Down DP (Memoization)</summary>

```python
from functools import cache


class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        # Memoize the number of ways to reach target from index idx with running sum total
        @cache
        def dfs(idx: int, total: int) -> int:
            if idx == len(nums):
                return 1 if total == target else 0
            return dfs(idx + 1, total + nums[idx]) + dfs(idx + 1, total - nums[idx])

        return dfs(0, 0)

# Time:  O(n · S) — n indices × (2S + 1) possible running sums, where S = sum(nums)
# Space: O(n · S) — memoization table stores up to O(n · S) states
```

</details>

<details>
<summary>Optimized: 1D Subset-Sum DP</summary>

```python
class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        total = sum(nums)
        # Subset sum goal = (total + target) / 2 must be an integer in [0, total]
        if abs(target) > total or (total + target) % 2:
            return 0

        goal = (total + target) // 2
        ways = [0] * (goal + 1)
        ways[0] = 1

        # Iterate backward so each element is counted at most once per subset
        for value in nums:
            for subtotal in range(goal, value - 1, -1):
                ways[subtotal] += ways[subtotal - value]

        return ways[goal]

# Time:  O(n · S) — outer loop over n numbers, inner loop up to goal <= S = sum(nums)
# Space: O(S)     — 1D DP array of length goal + 1
```

</details>
