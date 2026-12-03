# 45. Jump Game II

Medium

Start at index `0` of the nonempty array `nums`. From index `i`, you may move forward by any integer distance from `0` through `nums[i]`, provided you stay inside the array.

Return the fewest jumps needed to reach the last index. The last index is guaranteed to be reachable.

### Example 1

**Input:** `nums = [2,3,1,1,4]`

**Output:** `2`

**Explanation:** Jump from index 0 to index 1, then to index 4.

### Example 2

**Input:** `nums = [2,3,0,1,4]`

**Output:** `2`

## Constraints

- `1 <= nums.length <= 10^4`
- `0 <= nums[i] <= 1000`
- The last index is reachable.

Source: [LeetCode statement](https://leetcode.com/problems/jump-game-ii/); verified against the [pinned public mirror](https://leetcode.doocs.org/en/lc/45/).
