# 300. Longest Increasing Subsequence

Medium

Return the greatest length of a strictly increasing subsequence of `nums`. A subsequence is formed by deleting zero or more elements without changing the order of the elements that remain. It need not be contiguous, and equal consecutive chosen values are not strictly increasing.

### Example 1
**Input:** `nums = [10, 9, 2, 5, 3, 7, 101, 18]`  
**Output:** `4`  
**Explanation:** One longest increasing subsequence is `[2, 3, 7, 101]`.

### Example 2
**Input:** `nums = [0, 1, 0, 3, 2, 3]`  
**Output:** `4`

### Example 3
**Input:** `nums = [7, 7, 7, 7, 7, 7, 7]`  
**Output:** `1`

## Constraints

- `1 <= len(nums) <= 2500`
- `-10^4 <= nums[i] <= 10^4`

## Follow-up

Can you achieve O(n log n) time?

---
Sources: [LeetCode](https://leetcode.com/problems/longest-increasing-subsequence/) · [Public statement mirror](https://leetcode.doocs.org/en/lc/300/). Statement and examples verified against the pinned public mirror; wording is original.
