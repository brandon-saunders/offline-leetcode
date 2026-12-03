# 48. Rotate Image

Medium

Rotate the square integer matrix `matrix` 90 degrees clockwise. Modify the provided matrix in place; do not allocate a second two-dimensional matrix. The method returns nothing.

## Example 1

**Input:** `matrix = [[1,2,3],[4,5,6],[7,8,9]]`

**Output:** `[[7,4,1],[8,5,2],[9,6,3]]`

**Explanation:** The output is the mutated matrix.

## Example 2

**Input:** `matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]`

**Output:** `[[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]`

**Explanation:** Rows of the original become columns, read from bottom to top.

## Constraints

- `n == len(matrix) == len(matrix[i])`.
- `1 <= n <= 20`.
- `-1000 <= matrix[i][j] <= 1000`.

Source: [LeetCode](https://leetcode.com/problems/rotate-image/); [public statement mirror](https://leetcode.doocs.org/en/lc/48/). Examples and bounds checked against the pinned public statement.
