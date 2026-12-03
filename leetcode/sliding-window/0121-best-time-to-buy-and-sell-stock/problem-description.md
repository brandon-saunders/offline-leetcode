# 121. Best Time to Buy and Sell Stock

Difficulty: Easy

`prices[i]` is the stock price on day `i`. You may buy one share on one day and sell it on a strictly later day, making at most one transaction. Return the largest profit possible, or 0 if no profitable transaction exists.

## Example 1

**Input:** `prices = [7, 1, 5, 3, 6, 4]`

**Output:** `5`

**Explanation:** Buy at 1 on day 2 and sell at 6 on day 5. Selling before buying is not allowed.

## Example 2

**Input:** `prices = [7, 6, 4, 3, 1]`

**Output:** `0`

**Explanation:** Every sale after a purchase loses money, so do nothing.

## Constraints

- `1 <= len(prices) <= 10^5`.
- `0 <= prices[i] <= 10^4`.

Source: [LeetCode](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) · [public statement mirror](https://leetcode.doocs.org/en/lc/121/). Examples and constraints verified against the pinned public statement.
