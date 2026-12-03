# 152. Maximum Product Subarray

Medium

Find the greatest product of any nonempty contiguous subarray of `nums`, and return that product. A one-element subarray has the value of that element as its product. Do not skip elements inside the chosen subarray.

### Example 1
**Input:** `nums = [2, 3, -2, 4]`  
**Output:** `6`  
**Explanation:** The subarray `[2, 3]` has product `6`.

### Example 2
**Input:** `nums = [-2, 0, -1]`  
**Output:** `0`  
**Explanation:** The two negative elements cannot be combined without also including the zero between them.

## Constraints

- `1 <= len(nums) <= 2 * 10^4`
- `-10 <= nums[i] <= 10`
- Every subarray product, including the answer, fits in a signed 32-bit integer.

---
Sources: [LeetCode](https://leetcode.com/problems/maximum-product-subarray/) · [Public statement mirror](https://leetcode.doocs.org/en/lc/152/). Statement and examples verified against the pinned public mirror; wording is original.
