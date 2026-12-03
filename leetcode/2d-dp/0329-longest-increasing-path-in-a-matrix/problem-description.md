# 329. Longest Increasing Path in a Matrix

Hard

Return the greatest number of cells on a strictly increasing path through the rectangular integer grid `matrix`.

A step may go to the cell immediately above, below, left, or right. Diagonal steps and wrapping across an edge are not allowed. A path may start at any cell.

### Example 1

**Input:** `matrix = [[9,9,4],[6,6,8],[2,1,1]]`  
**Output:** `4`  
**Explanation:** One longest path has values `1 → 2 → 6 → 9`.

The grid and one path, using zero-based `(row, column)` coordinates:

| Row | Column 0 | Column 1 | Column 2 |
| --- | --- | --- | --- |
| 0 | 9 | 9 | 4 |
| 1 | 6 | 6 | 8 |
| 2 | 2 | 1 | 1 |

Path: `(2,1) → (2,0) → (1,0) → (0,0)`.

### Example 2

**Input:** `matrix = [[3,4,5],[3,2,6],[2,2,1]]`  
**Output:** `4`  
**Explanation:** Values `3 → 4 → 5 → 6` form a longest path, at coordinates `(0,0) → (0,1) → (0,2) → (1,2)`; diagonals are not permitted.

### Example 3

**Input:** `matrix = [[1]]`  
**Output:** `1`

## Constraints

- `m == len(matrix)` and `n == len(matrix[i])`.
- `1 <= m, n <= 200`.
- `0 <= matrix[i][j] <= 2**31 - 1`.

## Sources

Specification and examples verified against [LeetCode](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) and its [public statement mirror](https://leetcode.doocs.org/en/lc/329/).
