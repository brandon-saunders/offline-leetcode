# 53. Maximum Subarray

Medium

Given a nonempty integer array `nums`, return the largest possible sum of a nonempty contiguous subarray. A subarray uses consecutive positions; it may be the entire array.

### Example 1

**Input:** `nums = [-2,1,-3,4,-1,2,1,-5,4]`

**Output:** `6`

**Explanation:** The consecutive elements `[4,-1,2,1]` sum to 6.

### Example 2

**Input:** `nums = [1]`

**Output:** `1`

**Explanation:** Choose the only element.

### Example 3

**Input:** `nums = [5,4,-1,7,8]`

**Output:** `23`

**Explanation:** Choose the entire array.

## Constraints

- `1 <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

## Follow-up

After finding a linear-time solution, try a divide-and-conquer solution as well.

Source: [LeetCode statement](https://leetcode.com/problems/maximum-subarray/); verified against the [pinned public mirror](https://leetcode.doocs.org/en/lc/53/).
