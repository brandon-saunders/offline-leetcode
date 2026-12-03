# 11. Container With Most Water

Medium

At integer position `i`, a vertical line runs from `(i, 0)` to `(i, height[i])`. Choose two lines that, together with the horizontal axis, hold the greatest amount of water. The container must remain upright, not tilted. Return its maximum capacity.

## Examples

### Example 1
**Input:** `height = [1,8,6,2,5,4,8,3,7]`  
**Output:** `49`  
**Explanation:** Choose the lines at positions 1 and 8: their separation is 7 and their usable height is 7.

The original picture's line heights are represented below; positions are zero-based.

| Position | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Height | 1 | 8 | 6 | 2 | 5 | 4 | 8 | 3 | 7 |

### Example 2
**Input:** `height = [1,1]`  
**Output:** `1`

## Constraints

- `n == len(height)`
- `2 <= n <= 10^5`
- `0 <= height[i] <= 10^4`

*Sources: [LeetCode](https://leetcode.com/problems/container-with-most-water/) and [public statement mirror](https://leetcode.doocs.org/en/lc/11/). Examples and bounds verified against the pinned mirror.*
