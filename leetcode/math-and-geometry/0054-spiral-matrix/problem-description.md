# 54. Spiral Matrix

Medium

Return the entries of an `m x n` integer matrix in clockwise spiral order: start at the top-left corner, traverse the outer boundary, then continue inward.

## Example 1

**Input:** `matrix = [[1,2,3],[4,5,6],[7,8,9]]`

**Output:** `[1,2,3,6,9,8,7,4,5]`

## Example 2

**Input:** `matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]`

**Output:** `[1,2,3,4,8,12,11,10,9,5,6,7]`

## Constraints

- `m == len(matrix)` and `n == len(matrix[i])`.
- `1 <= m, n <= 10`.
- `-100 <= matrix[i][j] <= 100`.

Source: [LeetCode](https://leetcode.com/problems/spiral-matrix/); [public statement mirror](https://leetcode.doocs.org/en/lc/54/). Examples and bounds checked against the pinned public statement.
