# 33. Search in Rotated Sorted Array

Medium

An array of distinct integers was sorted in increasing order, then possibly rotated to the left by some number of positions. A left rotation at index `k` changes it to `nums[k:] + nums[:k]`; leaving it unchanged is allowed.

Given the resulting `nums` and an integer `target`, return the target's zero-based index, or `-1` if absent. Your algorithm must take `O(log n)` time.

## Examples

### Example 1
**Input:** `nums = [4,5,6,7,0,1,2], target = 0`  
**Output:** `4`

### Example 2
**Input:** `nums = [4,5,6,7,0,1,2], target = 3`  
**Output:** `-1`

### Example 3
**Input:** `nums = [1], target = 0`  
**Output:** `-1`

## Constraints

- `1 <= len(nums) <= 5000`.
- `-10^4 <= nums[i], target <= 10^4`.
- All elements are distinct.
- `nums` is an increasing sorted array, possibly rotated.

Source: [LeetCode](https://leetcode.com/problems/search-in-rotated-sorted-array/) · [public statement mirror](https://leetcode.doocs.org/en/lc/33/).
