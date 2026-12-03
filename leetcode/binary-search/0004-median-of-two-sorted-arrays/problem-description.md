# 4. Median of Two Sorted Arrays

Hard

Given two integer arrays `nums1` and `nums2`, each sorted in non-decreasing order, return the median of their combined values. For an even number of values, the median is the average of the two middle values.

Your algorithm must run in `O(log(m + n))` time, where `m` and `n` are the array lengths.

## Examples

### Example 1
**Input:** `nums1 = [1,3], nums2 = [2]`  
**Output:** `2.00000`  
The combined order is `[1,2,3]`.

### Example 2
**Input:** `nums1 = [1,2], nums2 = [3,4]`  
**Output:** `2.50000`  
The middle values of `[1,2,3,4]` are 2 and 3.

## Constraints

- `m == len(nums1)`, `n == len(nums2)`.
- `0 <= m, n <= 1000` and `1 <= m + n <= 2000`.
- `-10^6 <= nums1[i], nums2[i] <= 10^6`.
- Both arrays are sorted in non-decreasing order.

Source: [LeetCode](https://leetcode.com/problems/median-of-two-sorted-arrays/) · [public statement mirror](https://leetcode.doocs.org/en/lc/4/).
