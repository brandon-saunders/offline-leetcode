# 167. Two Sum II - Input Array Is Sorted

Medium

The integer array `numbers` is already sorted in nondecreasing order. Find its two distinct positions whose values add to `target`. Exactly one pair exists.

Return the **1-based** positions as `[index1, index2]` with `index1 < index2`. You cannot use the same element twice. Your algorithm must use constant extra space.

## Examples

### Example 1
**Input:** `numbers = [2,7,11,15], target = 9`  
**Output:** `[1,2]`  
**Explanation:** Values 2 and 7 occupy positions 1 and 2.

### Example 2
**Input:** `numbers = [2,3,4], target = 6`  
**Output:** `[1,3]`  
**Explanation:** Values 2 and 4 add to 6.

### Example 3
**Input:** `numbers = [-1,0], target = -1`  
**Output:** `[1,2]`  
**Explanation:** Both elements are used.

## Constraints

- `2 <= len(numbers) <= 3 * 10^4`
- `-1000 <= numbers[i] <= 1000`
- `numbers` is sorted in nondecreasing order.
- `-1000 <= target <= 1000`
- Exactly one valid index pair exists.

*Sources: [LeetCode](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) and [public statement mirror](https://leetcode.doocs.org/en/lc/167/). Examples and bounds verified against the pinned mirror.*
