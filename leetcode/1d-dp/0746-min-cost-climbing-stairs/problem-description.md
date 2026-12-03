# 746. Min Cost Climbing Stairs

Difficulty: Easy

A staircase has steps indexed `0` through `len(cost) - 1`. Paying `cost[i]` at step `i` lets you move up either one or two steps. You may start at index 0 or index 1.

Return the minimum total payment needed to reach the top, the position at index `len(cost)` just beyond the last step. The top itself has no cost.

## Example 1

**Input:** `cost = [10,15,20]`

**Output:** `15`

**Explanation:** Start at index 1, pay 15, and move two steps directly to the top.

## Example 2

**Input:** `cost = [1,100,1,1,1,100,1,1,100,1]`

**Output:** `6`

**Explanation:** Pay at indices `0,2,4,6,7,9`, then move to the top. Each visited step costs 1, so the total is 6.

## Constraints

- `2 <= cost.length <= 1000`
- `0 <= cost[i] <= 999`

Source: [LeetCode](https://leetcode.com/problems/min-cost-climbing-stairs/); specification cross-checked against the [pinned public mirror](https://leetcode.doocs.org/en/lc/746/).
