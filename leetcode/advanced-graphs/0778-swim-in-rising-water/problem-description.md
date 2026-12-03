# 778. Swim in Rising Water

Hard

In an `n × n` grid, `grid[r][c]` is the elevation of a cell. At time `t`, cells with elevation at most `t` can be occupied. You may swim between horizontally or vertically adjacent cells when both are available, and swimming itself takes no time.

Starting at `(0, 0)`, return the earliest time you can reach `(n - 1, n - 1)` without leaving the grid.

## Example 1

**Input:** `grid = [[0,2],[1,3]]`

**Output:** `3`

**Explanation:** The destination is unavailable before time 3; at time 3 every cell is available.

| Row / column | 0 | 1 |
| --- | ---: | ---: |
| 0 | 0 (start) | 2 |
| 1 | 1 | 3 (finish) |

## Example 2

**Input:** `grid = [[0,1,2,3,4],[24,23,22,21,5],[12,13,14,15,16],[11,17,18,19,20],[10,9,8,7,6]]`

**Output:** `16`

**Explanation:** One route follows the top row to 4, then 5 → 16 → 15 → 14 → 13 → 12 → 11 → 10 → 9 → 8 → 7 → 6. Its highest elevation is 16. The grid is shown below; movement is only between neighboring cells, not consecutive numbers in general.

| Row / column | 0 | 1 | 2 | 3 | 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 (start) | 1 | 2 | 3 | 4 |
| 1 | 24 | 23 | 22 | 21 | 5 |
| 2 | 12 | 13 | 14 | 15 | 16 |
| 3 | 11 | 17 | 18 | 19 | 20 |
| 4 | 10 | 9 | 8 | 7 | 6 (finish) |

## Constraints

- `1 <= n <= 50`.
- `grid` has exactly `n` rows and `n` columns.
- `0 <= grid[r][c] < n²`.
- All elevations are distinct.

Source: [LeetCode](https://leetcode.com/problems/swim-in-rising-water/) · [public statement mirror](https://leetcode.doocs.org/en/lc/778/).
