# 73. Set Matrix Zeroes

Medium

For every zero in the original integer matrix, set its entire row and its entire column to zero. Perform the changes in place and return nothing. Newly written zeroes do not trigger additional clearing.

## Example 1

**Input:** `matrix = [[1,1,1],[1,0,1],[1,1,1]]`

**Output:** `[[1,0,1],[0,0,0],[1,0,1]]`

## Example 2

**Input:** `matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]`

**Output:** `[[0,0,0,0],[0,4,5,0],[0,3,1,0]]`

## Constraints

- `m == len(matrix)` and `n == len(matrix[0])`.
- `1 <= m, n <= 200`.
- `-2**31 <= matrix[i][j] <= 2**31 - 1`.

## Follow-up

A full copy needs `O(m*n)` extra space; tracking affected rows and columns needs `O(m+n)`. Can you achieve constant auxiliary space?

Source: [LeetCode](https://leetcode.com/problems/set-matrix-zeroes/); [public statement mirror](https://leetcode.doocs.org/en/lc/73/). Examples and bounds checked against the pinned public statement.
