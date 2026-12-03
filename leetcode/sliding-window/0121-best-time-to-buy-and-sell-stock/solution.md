# Solution: Best Time to Buy and Sell Stock

## Baseline
- Fix each day as the sell day and pair it with the cheapest purchase price seen on any earlier day.
- Track the running minimum price (`min_price`) and the maximum profit (`best`) in a single left-to-right pass.
- For each price, update `best` with `price - min_price` and then update `min_price` if the current price is lower.
- Initialize `best` to `0` so that monotonically decreasing prices return `0` (no transaction).

## Complexity
**Time**: O(n)
- A single pass scans all `n` prices once.
- Each iteration performs only constant-time comparisons and arithmetic.

```python
for price in prices:                      # O(n) iterations
    best = max(best, price - min_price)   # O(1)
    min_price = min(min_price, price)     # O(1)
```

**Space**: O(1)
- Only two scalar variables (`min_price` and `best`) are maintained across the scan.

```python
min_price = prices[0]
best = 0  # O(1) auxiliary state
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        best = 0

        # Try every valid (buy, sell) pair where buy < sell
        for buy in range(n):
            for sell in range(buy + 1, n):
                best = max(best, prices[sell] - prices[buy])

        return best

# Time:  O(n²) — checks all n(n - 1)/2 buy/sell pairs
# Space: O(1)  — only tracks loop indices and the best profit
```

</details>

<details>
<summary>Optimized: One-Pass Minimum Price</summary>

```python
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = prices[0]
        best = 0

        for price in prices[1:]:
            # Profit if we sell today after buying at the cheapest earlier price
            best = max(best, price - min_price)
            # Update the cheapest buy price for future sell days
            min_price = min(min_price, price)

        return best

# Time:  O(n) — single pass over prices with O(1) work per day
# Space: O(1) — only stores min_price and best profit
```

</details>
