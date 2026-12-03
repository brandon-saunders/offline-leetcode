# 1046. Last Stone Weight

Easy

Repeatedly smash the two heaviest stones in `stones`. If their weights are equal, both disappear. Otherwise, the lighter stone disappears and the heavier is replaced by a stone whose weight is the difference.

Return the weight of the sole remaining stone, or `0` if no stones remain.

### Example 1

**Input:** `stones = [2,7,4,1,8,1]`

**Output:** `1`

**Explanation:** The heaviest pairs produce differences 1, 2, 1, and 0; after discarding the equal pair, one stone of weight 1 remains.

### Example 2

**Input:** `stones = [1]`

**Output:** `1`

## Constraints

- `1 <= len(stones) <= 30`
- `1 <= stones[i] <= 1000`

Source: [LeetCode](https://leetcode.com/problems/last-stone-weight/) · [public statement mirror](https://leetcode.doocs.org/en/lc/1046/).
