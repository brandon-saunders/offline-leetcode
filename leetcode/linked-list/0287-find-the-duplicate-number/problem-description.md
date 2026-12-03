# 287. Find the Duplicate Number

Medium

An array `nums` has `n + 1` entries, each between `1` and `n` inclusive. Exactly one distinct value occurs more than once; it can occur two or more times. Return that value.

You must leave `nums` unchanged and use only constant extra space.

## Example 1
**Input:** `nums = [1,3,4,2,2]`  
**Output:** `2`

## Example 2
**Input:** `nums = [3,1,3,4,2]`  
**Output:** `3`

## Example 3
**Input:** `nums = [3,3,3,3,3]`  
**Output:** `3`

## Constraints

- `1 <= n <= 10^5`.
- `len(nums) == n + 1`.
- `1 <= nums[i] <= n`.
- Exactly one integer occurs at least twice; every other integer that occurs appears once.

## Follow-up

- Why must at least one duplicate exist?
- Can you solve this in linear time?

## Sources

Specification and examples verified against [LeetCode](https://leetcode.com/problems/find-the-duplicate-number/) and its [public statement mirror](https://leetcode.doocs.org/en/lc/287/).
