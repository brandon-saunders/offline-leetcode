# 213. House Robber II

Medium

Houses stand in a circle, and `nums[i]` is the money at house `i`. Neighboring houses cannot both be selected without triggering an alarm. The first and last houses are neighbors too. Return the maximum total obtainable from a selection with no adjacent pair. A single house may be selected when it is the only house.

### Example 1
**Input:** `nums = [2, 3, 2]`  
**Output:** `3`  
**Explanation:** Houses 1 and 3 are neighbors, so their two amounts cannot be combined.

### Example 2
**Input:** `nums = [1, 2, 3, 1]`  
**Output:** `4`  
**Explanation:** Taking houses 1 and 3 yields `1 + 3 = 4`.

### Example 3
**Input:** `nums = [1, 2, 3]`  
**Output:** `3`

## Constraints

- `1 <= len(nums) <= 100`
- `0 <= nums[i] <= 1000`

---
Sources: [LeetCode](https://leetcode.com/problems/house-robber-ii/) · [Public statement mirror](https://leetcode.doocs.org/en/lc/213/). Statement and examples verified against the pinned public mirror; wording is original.
