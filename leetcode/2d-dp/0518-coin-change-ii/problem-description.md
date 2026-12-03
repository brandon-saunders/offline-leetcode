# 518. Coin Change II

Medium

Given distinct coin denominations `coins` and a nonnegative `amount`, return the number of combinations of coins whose total is exactly `amount`. Each denomination is available in unlimited quantity.

Coin order does not distinguish combinations. Return `0` if no combination has the required total. The final count is guaranteed to fit in a signed 32-bit integer.

### Example 1

**Input:** `amount = 5, coins = [1,2,5]`  
**Output:** `4`  
**Explanation:** The combinations are `5`, `2+2+1`, `2+1+1+1`, and `1+1+1+1+1`.

### Example 2

**Input:** `amount = 3, coins = [2]`  
**Output:** `0`  
**Explanation:** Coins of value two cannot total three.

### Example 3

**Input:** `amount = 10, coins = [10]`  
**Output:** `1`

## Constraints

- `1 <= len(coins) <= 300`.
- `1 <= coins[i] <= 5000`.
- All denominations in `coins` are distinct.
- `0 <= amount <= 5000`.
- The final answer fits in a signed 32-bit integer.

## Sources

Specification and examples verified against [LeetCode](https://leetcode.com/problems/coin-change-ii/) and its [public statement mirror](https://leetcode.doocs.org/en/lc/518/).
