# 312. Burst Balloons

Hard

An array `nums` labels a row of balloons. Burst every balloon, choosing the order.
When a balloon with value `x` is burst, earn `left * x * right` coins, where
`left` and `right` are the values of its nearest still-unburst neighbors. A
missing neighbor beyond either end has value one. Removing a balloon makes its
two remaining neighbors adjacent.

Return the maximum total coins obtainable.

### Example 1
**Input:** `nums = [3,1,5,8]`  
**Output:** `167`

One optimal order is represented by these changing rows:

| Before burst | Value burst | Coins | After burst |
| --- | --- | --- | --- |
| `[3,1,5,8]` | 1 | `3*1*5 = 15` | `[3,5,8]` |
| `[3,5,8]` | 5 | `3*5*8 = 120` | `[3,8]` |
| `[3,8]` | 3 | `1*3*8 = 24` | `[8]` |
| `[8]` | 8 | `1*8*1 = 8` | `[]` |

### Example 2
**Input:** `nums = [1,5]`  
**Output:** `10`

### Constraints
- `n == len(nums)`.
- `1 <= n <= 300`.
- `0 <= nums[i] <= 100`.

Source: [LeetCode](https://leetcode.com/problems/burst-balloons/); [public statement mirror](https://leetcode.doocs.org/en/lc/312/).
