# 74. Search a 2D Matrix

Medium

Given an `m`-by-`n` integer matrix `matrix` and an integer `target`, return `true` if any cell contains `target`; otherwise return `false`.

Values never decrease as you move across a row from left to right. The first value of each row after the first is strictly greater than the last value of the row above it.

Your solution must run in `O(log(m * n))` time.

### Example 1

**Input:** `matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3`

| Column 0 | Column 1 | Column 2 | Column 3 |
| ---: | ---: | ---: | ---: |
| 1 | **3** | 5 | 7 |
| 10 | 11 | 16 | 20 |
| 23 | 30 | 34 | 60 |

**Output:** `true`

### Example 2

**Input:** `matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13`

**Output:** `false`

### Constraints

- The matrix has `m` rows, each with exactly `n` columns.
- `1 <= m, n <= 100`.
- `-10,000 <= matrix[i][j], target <= 10,000`.

<!-- Sources: https://leetcode.com/problems/search-a-2d-matrix/ ; https://leetcode.doocs.org/en/lc/74/ -->
