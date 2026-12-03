# 198. House Robber

Medium

The entries of `nums` give the money in houses along a straight street, in order. You may take money from any selection of houses, but taking from two adjacent houses triggers an alarm. Return the greatest total you can take without selecting neighboring houses.

### Example 1
**Input:** `nums = [1, 2, 3, 1]`  
**Output:** `4`  
**Explanation:** Take from houses 1 and 3, for `1 + 3 = 4`.

### Example 2
**Input:** `nums = [2, 7, 9, 3, 1]`  
**Output:** `12`  
**Explanation:** Houses 1, 3, and 5 give `2 + 9 + 1 = 12`.

## Constraints

- `1 <= len(nums) <= 100`
- `0 <= nums[i] <= 400`

---
Sources: [LeetCode](https://leetcode.com/problems/house-robber/) · [Public statement mirror](https://leetcode.doocs.org/en/lc/198/). Statement and examples verified against the pinned public mirror; wording is original.
