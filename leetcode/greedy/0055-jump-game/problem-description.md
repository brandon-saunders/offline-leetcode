# 55. Jump Game

Medium

You begin at index `0` of a nonempty integer array `nums`. A value `nums[i]` lets you jump forward by any distance up to that value, without leaving the array. Return whether the last index can be reached.

### Example 1

**Input:** `nums = [2,3,1,1,4]`

**Output:** `true`

**Explanation:** A path is index 0 to index 1 to index 4.

### Example 2

**Input:** `nums = [3,2,1,0,4]`

**Output:** `false`

**Explanation:** No reachable index can jump past index 3, whose jump length is zero.

## Constraints

- `1 <= nums.length <= 10^4`
- `0 <= nums[i] <= 10^5`

Source: [LeetCode statement](https://leetcode.com/problems/jump-game/); verified against the [pinned public mirror](https://leetcode.doocs.org/en/lc/55/).
