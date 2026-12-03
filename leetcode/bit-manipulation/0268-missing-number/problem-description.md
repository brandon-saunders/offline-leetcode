# 268. Missing Number

Easy

The array `nums` has length `n` and contains distinct integers chosen from `[0, n]`. Exactly one integer in that inclusive range is absent. Return it.

**Follow-up:** Can you achieve `O(n)` time and `O(1)` extra space?

### Example 1
**Input:** `nums = [3,0,1]`  
**Output:** `2`  
**Explanation:** The range is `[0,3]`, and only `2` is absent.

### Example 2
**Input:** `nums = [0,1]`  
**Output:** `2`  
**Explanation:** The range is `[0,2]`, and only `2` is absent.

### Example 3
**Input:** `nums = [9,6,4,2,3,5,7,0,1]`  
**Output:** `8`  
**Explanation:** The range is `[0,9]`, and only `8` is absent.

## Constraints

- `n == nums.length`.
- `1 <= n <= 10^4`.
- `0 <= nums[i] <= n`.
- All entries of `nums` are distinct.

Source: [LeetCode](https://leetcode.com/problems/missing-number/) · [public statement mirror](https://leetcode.doocs.org/en/lc/268/).
