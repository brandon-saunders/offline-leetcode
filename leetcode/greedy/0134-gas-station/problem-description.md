# 134. Gas Station

Medium

There are `n` stations on a clockwise circular route. At station `i` you receive `gas[i]` units of fuel, and traveling to station `(i + 1) % n` uses `cost[i]` units. Your tank has no capacity limit and is initially empty.

Return the index of a station from which you can finish one full circuit without running out of fuel, or `-1` if none exists. Whenever a valid starting station exists, it is guaranteed to be unique.

### Example 1

**Input:** `gas = [1,2,3,4,5], cost = [3,4,5,1,2]`

**Output:** `3`

**Explanation:** Starting at 3, the fuel left after each leg is 3, 6, 4, 2, 0, in route order 3, 4, 0, 1, 2.

### Example 2

**Input:** `gas = [2,3,4], cost = [3,4,3]`

**Output:** `-1`

**Explanation:** Starting at 0 or 1 fails immediately; starting at 2 fails before finishing the circuit.

## Constraints

- `n == gas.length == cost.length`
- `1 <= n <= 10^5`
- `0 <= gas[i], cost[i] <= 10^4`
- If a solution exists, its starting index is unique.

Source: [LeetCode statement](https://leetcode.com/problems/gas-station/); verified against the [pinned public mirror](https://leetcode.doocs.org/en/lc/134/).
