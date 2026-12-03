# 704. Binary Search

Easy

Given an increasing array `nums` of distinct integers and an integer `target`, return its zero-based index if present, or `-1` otherwise.

Your algorithm must take `O(log n)` time.

## Examples

### Example 1
**Input:** `nums = [-1,0,3,5,9,12], target = 9`  
**Output:** `4`  
Value 9 occurs at index 4.

### Example 2
**Input:** `nums = [-1,0,3,5,9,12], target = 2`  
**Output:** `-1`  
Value 2 is absent.

## Constraints

- `1 <= len(nums) <= 10^4`.
- `-10^4 < nums[i], target < 10^4` (strict inequalities).
- All entries are unique and sorted in increasing order.

Source: [LeetCode](https://leetcode.com/problems/binary-search/) · [public statement mirror](https://leetcode.doocs.org/en/lc/704/).
