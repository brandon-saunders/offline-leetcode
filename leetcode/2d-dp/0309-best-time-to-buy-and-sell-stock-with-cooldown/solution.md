# Solution: Best Time to Buy and Sell Stock with Cooldown

## Baseline
- Model each day's end-of-day portfolio with three scalar states: `hold` (owning a share), `sold` (just sold today, triggering tomorrow's cooldown), and `ready` (flat and allowed to buy).
- Initialize `ready = 0` and set `hold = sold = -inf` before day 0 since you cannot start holding or having just sold.
- For each day's `price`, simultaneously update `hold = max(hold, ready - price)`, `sold = hold + price`, and `ready = max(ready, sold)`.
- Simultaneous assignment guarantees every transition reads only yesterday's values so a sale cannot fund a purchase on the same day or during cooldown.
- Return `max(ready, sold)` after processing all prices so only realized profits are counted.

## Complexity
**Time**: O(n)
- The algorithm makes a single linear pass over all `n` prices.
- Each day performs O(1) arithmetic to update the three state variables.

```python
for price in prices:  # O(n) single pass
    hold, sold, ready = (
        max(hold, ready - price),
        hold + price,
        max(ready, sold),
    )
```

**Space**: O(1)
- Only three scalar variables (`hold`, `sold`, `ready`) are maintained across iterations.
- No DP arrays or recursion stack are allocated.

```python
hold = sold = float("-inf")  # O(1) auxiliary state
ready = 0
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        def dfs(day: int, holding: bool) -> int:
            # Past the last day, no more profit can be made
            if day >= len(prices):
                return 0
            # Option 1: do nothing today
            best = dfs(day + 1, holding)
            if holding:
                # Option 2: sell today and skip day + 1 due to cooldown
                best = max(best, prices[day] + dfs(day + 2, False))
            else:
                # Option 2: buy today
                best = max(best, -prices[day] + dfs(day + 1, True))
            return best

        return dfs(0, False)

# Time:  O(2^n) — each day branches into two choices (act or skip) over n days
# Space: O(n)   — recursion stack depth is at most n
```

</details>

<details>
<summary>Optimized: Top-Down Memoization</summary>

```python
from functools import lru_cache


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        @lru_cache(maxsize=None)
        def dfs(day: int, holding: bool) -> int:
            if day >= len(prices):
                return 0
            # Option 1: skip today
            best = dfs(day + 1, holding)
            if holding:
                # Option 2: sell today and jump past the 1-day cooldown
                best = max(best, prices[day] + dfs(day + 2, False))
            else:
                # Option 2: buy today
                best = max(best, -prices[day] + dfs(day + 1, True))
            return best

        return dfs(0, False)

# Time:  O(n) — 2n unique (day, holding) states, each computed once in O(1)
# Space: O(n) — memoization cache and recursion stack each hold up to O(n) entries
```

</details>

<details>
<summary>Optimized: State-Machine DP</summary>

```python
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # hold: owns 1 share; sold: sold today (cooldown tomorrow); ready: flat and free to buy
        hold = sold = float("-inf")
        ready = 0

        for price in prices:
            # Update simultaneously so all transitions use yesterday's states
            hold, sold, ready = (
                max(hold, ready - price),  # keep holding or buy from ready
                hold + price,              # sell held share today
                max(ready, sold),          # stay ready or finish cooldown from yesterday's sale
            )

        return max(ready, sold)

# Time:  O(n) — single pass over the prices list with O(1) work per day
# Space: O(1) — tracks only three scalar state variables
```

</details>
