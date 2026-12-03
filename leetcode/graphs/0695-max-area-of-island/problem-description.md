# 695. Max Area of Island

Medium

Treat `1` as land and `0` as water in the rectangular binary matrix `grid`.
An island consists of land cells joined through shared edges, not just corners.
Outside the matrix is water. An island's area is its number of land cells.
Return the largest island area, or `0` when there is no land.

### Example 1
**Input:** `grid = [[0,0,1,0,0,0,0,1,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,1,1,0,1,0,0,0,0,0,0,0,0],[0,1,0,0,1,1,0,0,1,0,1,0,0],[0,1,0,0,1,1,0,0,1,1,1,0,0],[0,0,0,0,0,0,0,0,0,0,1,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,0,0,0,0,0,0,1,1,0,0,0,0]]`

**Output:** `6`

**Explanation:** The six cells at zero-based coordinates `(3,8), (3,10), (4,8), (4,9), (4,10), (5,10)` form the largest island. The five-cell island below it only touches it diagonally, so their areas do not combine.

### Example 2
**Input:** `grid = [[0,0,0,0,0,0,0,0]]`

**Output:** `0`

## Constraints

- `m == len(grid)`, `n == len(grid[i])`.
- `1 <= m, n <= 50`.
- Every cell is `0` or `1`.

Source: [LeetCode](https://leetcode.com/problems/max-area-of-island/) · [pinned statement mirror](https://leetcode.doocs.org/en/lc/695/). 
