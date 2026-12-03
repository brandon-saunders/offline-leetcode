# 153. Find Minimum in Rotated Sorted Array

Medium

An array of distinct integers was sorted in increasing order, then rotated to the right between 1 and `n` times, where `n` is its length. One right rotation moves the last element to the front; `n` rotations leave the array unchanged.

Return its minimum element in `O(log n)` time.

## Examples

### Example 1
**Input:** `nums = [3,4,5,1,2]`  
**Output:** `1`  
The sorted array `[1,2,3,4,5]` was right-rotated three times.

### Example 2
**Input:** `nums = [4,5,6,7,0,1,2]`  
**Output:** `0`  
The sorted array was right-rotated four times.

### Example 3
**Input:** `nums = [11,13,15,17]`  
**Output:** `11`  
Four right rotations preserve this array.

## Constraints

- `n == len(nums)` and `1 <= n <= 5000`.
- `-5000 <= nums[i] <= 5000`.
- The array is sorted and right-rotated between 1 and `n` times.
- All values are unique.

Source: [LeetCode](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) · [public statement mirror](https://leetcode.doocs.org/en/lc/153/).
