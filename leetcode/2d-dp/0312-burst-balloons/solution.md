# Solution: Burst Balloons

## Baseline
- Pad `nums` with a `1` at both ends so boundary products stay uniform without special cases.
- Instead of choosing which balloon to burst first, choose which balloon `last` to burst **last** inside an open interval `(left, right)`.
- Because `last` stays intact until all other balloons in `(left, right)` are gone, the left and right subintervals `(left, last)` and `(last, right)` are completely independent.
- Fill `dp[left][right]` by increasing interval width, maximizing `dp[left][last] + dp[last][right] + values[left] * values[last] * values[right]`.
- Return `dp[0][n + 1]` for the full padded interval.

## Complexity
**Time**: O(n³)
- There are O(n²) open intervals `(left, right)` over the padded array of length `n + 2`.
- Each interval tries up to O(n) interior choices for the `last` balloon in O(1) work per choice.
- Multiplying O(n²) subproblems by O(n) transitions gives O(n³) total time.

```python
for width in range(2, size):              # O(n) interval widths
    for left in range(size - width):      # O(n) starting positions
        right = left + width
        for last in range(left + 1, right):  # O(n) choices for last balloon
            ...
```

**Space**: O(n²)
- The 2D DP table `dp` stores one integer per `(left, right)` pair across `n + 2` indices.
- The padded `values` array uses O(n) space, which is dominated by O(n²).

```python
values = [1] + nums + [1]                 # O(n) padded copy
dp = [[0] * size for _ in range(size)]    # O(n²) DP table
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        # Try bursting every remaining balloon next and recurse on the shortened list
        def dfs(balloons: list[int]) -> int:
            if not balloons:
                return 0
            best = 0
            for i in range(len(balloons)):
                left_val = balloons[i - 1] if i > 0 else 1
                right_val = balloons[i + 1] if i + 1 < len(balloons) else 1
                coins = left_val * balloons[i] * right_val
                best = max(best, coins + dfs(balloons[:i] + balloons[i + 1:]))
            return best

        return dfs(nums)

# Time:  O(n! · n) — tries all n! burst orders with O(n) list slicing per call
# Space: O(n²)     — recursion depth n, each frame holding a list slice up to length n
```

</details>

<details>
<summary>Optimized: Top-Down DP (Memoization)</summary>

```python
from functools import cache


class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        # Pad boundaries with 1 so every interior balloon has valid neighbors
        values = [1] + nums + [1]

        @cache
        def dp(left: int, right: int) -> int:
            # No balloons strictly between left and right
            if right - left <= 1:
                return 0
            best = 0
            # Try each balloon as the last one burst inside (left, right)
            for last in range(left + 1, right):
                coins = values[left] * values[last] * values[right]
                best = max(best, dp(left, last) + dp(last, right) + coins)
            return best

        return dp(0, len(values) - 1)

# Time:  O(n³) — O(n²) memoized intervals, each iterating over O(n) split points
# Space: O(n²) — memoization table stores O(n²) states (plus O(n) recursion stack)
```

</details>

<details>
<summary>Optimized: Bottom-Up Interval DP</summary>

```python
class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        # Pad with boundary 1s that are never burst
        values = [1] + nums + [1]
        size = len(values)
        # dp[left][right] = max coins from bursting all balloons strictly between left and right
        dp = [[0] * size for _ in range(size)]

        # Solve shorter intervals first so subintervals are ready
        for width in range(2, size):
            for left in range(size - width):
                right = left + width
                best = 0
                for last in range(left + 1, right):
                    coins = values[left] * values[last] * values[right]
                    best = max(best, dp[left][last] + dp[last][right] + coins)
                dp[left][right] = best

        return dp[0][-1]

# Time:  O(n³) — O(n²) intervals, each checking up to O(n) choices for the last balloon
# Space: O(n²) — stores the (n + 2) × (n + 2) DP table
```

</details>
