# 15. 3Sum

Medium

Return every distinct value triplet that can be formed from three different indices of `nums` and whose sum is zero. Do not repeat a triplet even if several index choices produce it. Both the triplets and their elements may appear in any order.

## Examples

### Example 1
**Input:** `nums = [-1,0,1,2,-1,-4]`  
**Output:** `[[-1,-1,2],[-1,0,1]]`  
**Explanation:** Indices `(0,1,2)` and `(1,2,4)` both produce the same value triplet `[-1,0,1]`; indices `(0,3,4)` produce `[-1,-1,2]`.

### Example 2
**Input:** `nums = [0,1,1]`  
**Output:** `[]`  
**Explanation:** The only three-element choice sums to 2.

### Example 3
**Input:** `nums = [0,0,0]`  
**Output:** `[[0,0,0]]`

## Constraints

- `3 <= len(nums) <= 3000`
- `-10^5 <= nums[i] <= 10^5`

*Sources: [LeetCode](https://leetcode.com/problems/3sum/) and [public statement mirror](https://leetcode.doocs.org/en/lc/15/). Examples and bounds verified against the pinned mirror.*
