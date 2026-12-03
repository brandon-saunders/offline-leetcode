# 1. Two Sum

Easy

Return the indices of two distinct entries in `nums` whose values sum to `target`. Exactly one pair of indices is valid. Either order of those two indices is accepted; an entry cannot be used twice.

### Example 1
**Input:** `nums = [2,7,11,15], target = 9`  
**Output:** `[0,1]`  
**Explanation:** Entries 0 and 1 sum to 9.

### Example 2
**Input:** `nums = [3,2,4], target = 6`  
**Output:** `[1,2]`

### Example 3
**Input:** `nums = [3,3], target = 6`  
**Output:** `[0,1]`

## Constraints

- `2 <= len(nums) <= 10^4`
- `-10^9 <= nums[i], target <= 10^9`
- There is exactly one valid answer.

## Follow-up

Can you improve on `O(n^2)` time?

---

Sources: [LeetCode](https://leetcode.com/problems/two-sum/); [public statement mirror](https://leetcode.doocs.org/en/lc/1/).
