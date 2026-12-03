# 42. Trapping Rain Water

Hard

Each entry of `height` is the nonnegative height of a bar of width 1. Rain falls on this elevation profile. Return the total volume of water that remains trapped between bars.

## Examples

### Example 1
**Input:** `height = [0,1,0,2,1,0,1,3,2,1,2,1]`  
**Output:** `6`  
**Explanation:** The following table replaces the elevation-and-water picture. Each column describes one unit-width position.

| Position | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bar height | 0 | 1 | 0 | 2 | 1 | 0 | 1 | 3 | 2 | 1 | 2 | 1 |
| Trapped water | 0 | 0 | 1 | 0 | 1 | 2 | 1 | 0 | 0 | 1 | 0 | 0 |

The water entries total 6.

### Example 2
**Input:** `height = [4,2,0,3,2,5]`  
**Output:** `9`

## Constraints

- `n == len(height)`
- `1 <= n <= 2 * 10^4`
- `0 <= height[i] <= 10^5`

*Sources: [LeetCode](https://leetcode.com/problems/trapping-rain-water/) and [public statement mirror](https://leetcode.doocs.org/en/lc/42/). Examples and bounds verified against the pinned mirror.*
