# 238. Product of Array Except Self

Medium

Build a list `answer` where `answer[i]` is the product of every entry in `nums` except the entry at index `i`. Use `O(n)` time and do not use division. Every prefix product, suffix product, and required answer fits in a signed 32-bit integer.

### Example 1
**Input:** `nums = [1,2,3,4]`  
**Output:** `[24,12,8,6]`

### Example 2
**Input:** `nums = [-1,1,0,-3,3]`  
**Output:** `[0,0,9,0,0]`

## Constraints

- `2 <= len(nums) <= 10^5`
- `-30 <= nums[i] <= 30`
- Every prefix and suffix product fits in a signed 32-bit integer.
- Every `answer[i]` fits in a signed 32-bit integer.

## Follow-up

Can you use `O(1)` auxiliary space when the returned array does not count toward extra space?

---

Sources: [LeetCode](https://leetcode.com/problems/product-of-array-except-self/); [public statement mirror](https://leetcode.doocs.org/en/lc/238/).
