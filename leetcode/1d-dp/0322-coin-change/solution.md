# Solution: Coin Change

## Baseline
- Define `dp[total]` as the fewest coins needed to make `total`, with `dp[0] = 0` and all other entries initialized to `amount + 1` (unreachable sentinel).
- Iterate `total` from `1` through `amount` so every smaller subproblem is solved before larger ones.
- For each `coin` in `coins` with `coin <= total`, update `dp[total] = min(dp[total], dp[total - coin] + 1)`.
- Return `-1` if `dp[amount]` is still `amount + 1`, otherwise return `dp[amount]`.

## Complexity
**Time**: O(amount · n)
- Let `n = len(coins)`; the outer loop runs `amount` times for subproblems `1` through `amount`.
- Each subproblem iterates over all `n` coin denominations in O(1) work per coin.
- Combining both loops gives O(amount · n) total time.

```python
for total in range(1, amount + 1):                        # O(amount)
    for coin in coins:                                    # O(n)
        if coin <= total:
            dp[total] = min(dp[total], dp[total - coin] + 1)
```

**Space**: O(amount)
- The `dp` array stores `amount + 1` integers, using O(amount) auxiliary space.

```python
dp = [0] + [amount + 1] * amount  # O(amount) space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        unreachable = amount + 1

        def dfs(rem: int) -> int:
            if rem == 0:
                return 0
            best = unreachable
            for coin in coins:
                if coin <= rem:
                    # Try using this coin and solve for the remaining amount
                    best = min(best, 1 + dfs(rem - coin))
            return best

        ans = dfs(amount)
        return -1 if ans >= unreachable else ans

# Time:  O(n^amount) — branches up to n = len(coins) ways per step down to 0
# Space: O(amount)   — recursion stack depth up to amount (when coin = 1)
```

</details>

<details>
<summary>Optimized: Dynamic Programming</summary>

```python
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        unreachable = amount + 1
        # dp[total] = minimum coins needed to form total
        dp = [0] + [unreachable] * amount

        for total in range(1, amount + 1):
            for coin in coins:
                if coin <= total:
                    dp[total] = min(dp[total], dp[total - coin] + 1)

        return -1 if dp[amount] == unreachable else dp[amount]

# Time:  O(amount · n) — computes amount states, each checking n = len(coins) coins
# Space: O(amount)     — stores the dp table of size amount + 1
```

</details>
