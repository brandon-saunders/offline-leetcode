# 994. Rotting Oranges

Medium

The rectangular matrix `grid` uses `0` for an empty cell, `1` for a fresh orange, and `2` for a rotten orange. Each minute, every fresh orange sharing an edge with an already rotten orange becomes rotten. Changes during a minute happen simultaneously.

Return the fewest elapsed minutes after which no fresh orange remains. Return `-1` if some fresh orange can never become rotten.

### Example 1
**Input:** `grid = [[2,1,1],[1,1,0],[0,1,1]]`

**Output:** `4`

The table gives each orange's rotting minute (`—` means empty):

| Column 0 | Column 1 | Column 2 |
| ---: | ---: | ---: |
| 0 | 1 | 2 |
| 1 | 2 | — |
| — | 3 | 4 |

### Example 2
**Input:** `grid = [[2,1,1],[0,1,1],[1,0,1]]`

**Output:** `-1`

**Explanation:** The fresh orange at `(2,0)` has no edge-connected route to a rotten orange.

### Example 3
**Input:** `grid = [[0,2]]`

**Output:** `0`

**Explanation:** There are no fresh oranges initially.

## Constraints

- `m == len(grid)`, `n == len(grid[i])`.
- `1 <= m, n <= 10`.
- Each cell is `0`, `1`, or `2`.

Source: [LeetCode](https://leetcode.com/problems/rotting-oranges/) · [pinned statement mirror](https://leetcode.doocs.org/en/lc/994/). 
