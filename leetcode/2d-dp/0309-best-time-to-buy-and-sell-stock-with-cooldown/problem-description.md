# 309. Best Time to Buy and Sell Stock with Cooldown

Medium

`prices[i]` is a stock's price on day `i`. Find the maximum total profit from any
number of complete buy-then-sell transactions, subject to these rules:

- Hold at most one share at a time; sell it before buying another.
- After selling, the following day is a cooldown day on which you cannot buy.

You do not have to trade.

### Example 1
**Input:** `prices = [1,2,3,0,2]`  
**Output:** `3`  
**Explanation:** Buy, sell, cooldown, buy, sell gives profits one and two.

### Example 2
**Input:** `prices = [1]`  
**Output:** `0`

### Constraints
- `1 <= len(prices) <= 5000`.
- `0 <= prices[i] <= 1000`.

Source: [LeetCode](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/); [public statement mirror](https://leetcode.doocs.org/en/lc/309/).
