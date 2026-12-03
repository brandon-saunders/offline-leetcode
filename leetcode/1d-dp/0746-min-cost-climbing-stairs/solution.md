# Solution: Min Cost Climbing Stairs

## Baseline
- Define `dp[i]` as the minimum cost to arrive at step `i` before paying `cost[i]`, with `dp[0] = dp[1] = 0` since starting at either step is free.
- To reach any step `i >= 2`, you must step from `i - 1` (paying `cost[i - 1]`) or from `i - 2` (paying `cost[i - 2]`).
- Apply the recurrence `dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2])` for `i` from `2` through `len(cost)`.
- Keep only the last two arrival costs in rolling variables (`two_back` and `one_back`) to avoid allocating a DP array.
- Return `one_back` once the loop reaches the top at index `len(cost)`.

## Complexity
**Time**: O(n)
- The loop runs once for each step from `2` to `n` (`n = len(cost)`), doing O(1) arithmetic and comparison per iteration.

```python
for i in range(2, len(cost) + 1):                               # O(n) steps
    curr = min(one_back + cost[i - 1], two_back + cost[i - 2])  # O(1)
    two_back, one_back = one_back, curr
```

**Space**: O(1)
- Only two rolling integer variables (`two_back` and `one_back`) are maintained instead of an O(n) DP table.

```python
two_back = one_back = 0  # O(1) auxiliary state
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        def dfs(step: int) -> int:
            # Starting at step 0 or step 1 is free
            if step <= 1:
                return 0
            # Arrive from 1 step below or 2 steps below
            from_one = dfs(step - 1) + cost[step - 1]
            from_two = dfs(step - 2) + cost[step - 2]
            return min(from_one, from_two)

        return dfs(len(cost))

# Time:  O(2^n) — each call branches into two recursive calls without memoization
# Space: O(n)   — recursion call stack depth up to n
```

</details>

<details>
<summary>Optimized: Dynamic Programming (Tabulation)</summary>

```python
class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)
        # dp[i] = minimum cost to reach step i
        dp = [0] * (n + 1)

        for i in range(2, n + 1):
            dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2])

        return dp[n]

# Time:  O(n) — computes each DP state once in O(1)
# Space: O(n) — stores the dp array of length n + 1
```

</details>

<details>
<summary>Optimized: Space-Optimized Dynamic Programming</summary>

```python
class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        # Rolling arrival costs for i - 2 and i - 1
        two_back = one_back = 0

        for i in range(2, len(cost) + 1):
            curr = min(one_back + cost[i - 1], two_back + cost[i - 2])
            two_back, one_back = one_back, curr

        return one_back

# Time:  O(n) — single pass from step 2 to the top
# Space: O(1) — only two rolling integer variables are stored
```

</details>
