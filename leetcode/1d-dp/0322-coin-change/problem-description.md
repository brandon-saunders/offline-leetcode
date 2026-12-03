# 322. Coin Change

Medium

The array `coins` lists available coin denominations, and `amount` is a target total. There is an unlimited supply of every listed denomination. Return the smallest number of coins whose values add exactly to `amount`; if it is impossible, return `-1`. Zero coins suffice for a target of zero.

### Example 1
**Input:** `coins = [1, 2, 5], amount = 11`  
**Output:** `3`  
**Explanation:** `11 = 5 + 5 + 1`.

### Example 2
**Input:** `coins = [2], amount = 3`  
**Output:** `-1`

### Example 3
**Input:** `coins = [1], amount = 0`  
**Output:** `0`

## Constraints

- `1 <= len(coins) <= 12`
- `1 <= coins[i] <= 2^31 - 1`
- `0 <= amount <= 10^4`

---
Sources: [LeetCode](https://leetcode.com/problems/coin-change/) · [Public statement mirror](https://leetcode.doocs.org/en/lc/322/). Statement and examples verified against the pinned public mirror; wording is original.
