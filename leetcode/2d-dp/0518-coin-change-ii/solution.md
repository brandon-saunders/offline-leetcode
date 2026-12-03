# Solution: Coin Change II

## Baseline
- Maintain a 1D DP array `ways[t]` representing the number of coin combinations summing to `t`, initialized with `ways[0] = 1`.
- Iterate over each denomination `coin` in the **outer** loop so combinations are counted without overcounting different permutations of the same coins.
- For each `coin`, iterate `total` **forward** from `coin` to `amount` and add `ways[total - coin]` to `ways[total]`.
- Forward iteration allows unlimited reuse of the current `coin` while preserving counts that exclude it.
- Return `ways[amount]` after all denominations have been processed.

## Complexity
**Time**: O(n · amount)
- Let `n = len(coins)`; the outer loop runs `n` times and the inner loop runs up to `amount + 1` times.
- Each inner step performs O(1) addition, giving O(n · amount) total time.

```python
for coin in coins:                         # O(n) denominations
    for total in range(coin, amount + 1):  # O(amount) subtotals
        ways[total] += ways[total - coin]
```

**Space**: O(amount)
- Only a single 1D array `ways` of length `amount + 1` is maintained in memory.

```python
ways = [0] * (amount + 1)  # O(amount) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        # Either take coins[idx] again or advance to the next denomination
        def dfs(idx: int, remaining: int) -> int:
            if remaining == 0:
                return 1
            if idx == len(coins) or remaining < 0:
                return 0
            return dfs(idx, remaining - coins[idx]) + dfs(idx + 1, remaining)

        return dfs(0, amount)

# Time:  O(2^(n + amount)) — exponential branching between taking and skipping coins
# Space: O(n + amount)     — worst-case recursion depth
```

</details>

<details>
<summary>Optimized: 2D Dynamic Programming</summary>

```python
class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        n = len(coins)
        # dp[i][t] = number of combinations using the first i coins to make total t
        dp = [[0] * (amount + 1) for _ in range(n + 1)]
        for i in range(n + 1):
            dp[i][0] = 1

        for i in range(1, n + 1):
            coin = coins[i - 1]
            for total in range(1, amount + 1):
                # Exclude the current coin
                dp[i][total] = dp[i - 1][total]
                # Include at least one copy of the current coin
                if total >= coin:
                    dp[i][total] += dp[i][total - coin]

        return dp[n][amount]

# Time:  O(n · amount) — fills an (n + 1) × (amount + 1) table in O(1) per cell
# Space: O(n · amount) — stores the full 2D DP table
```

</details>

<details>
<summary>Optimized: 1D Dynamic Programming</summary>

```python
class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        # ways[t] = number of combinations summing to t using processed coins
        ways = [0] * (amount + 1)
        ways[0] = 1

        # Outer coin loop avoids counting permutations; forward total loop allows coin reuse
        for coin in coins:
            for total in range(coin, amount + 1):
                ways[total] += ways[total - coin]

        return ways[amount]

# Time:  O(n · amount) — iterates over n coins and up to amount subtotals each
# Space: O(amount)     — single 1D DP array of size amount + 1
```

</details>
