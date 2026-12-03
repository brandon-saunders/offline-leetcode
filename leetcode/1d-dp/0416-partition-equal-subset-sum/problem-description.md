# 416. Partition Equal Subset Sum

Difficulty: Medium

Decide whether all elements of `nums` can be separated into two subsets with the same sum. Each array position must belong to exactly one of the two subsets. Return `True` if such a partition exists, otherwise return `False`.

## Example 1

**Input:** `nums = [1,5,11,5]`

**Output:** `true`

**Explanation:** The groups `[1,5,5]` and `[11]` both sum to 11.

## Example 2

**Input:** `nums = [1,2,3,5]`

**Output:** `false`

**Explanation:** There is no equal-sum partition.

## Constraints

- `1 <= nums.length <= 200`
- `1 <= nums[i] <= 100`

Source: [LeetCode](https://leetcode.com/problems/partition-equal-subset-sum/); specification cross-checked against the [pinned public mirror](https://leetcode.doocs.org/en/lc/416/).
