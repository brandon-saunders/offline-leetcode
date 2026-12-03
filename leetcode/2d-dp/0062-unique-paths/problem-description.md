# 62. Unique Paths

Medium

A robot starts at the top-left cell of a grid with `m` rows and `n` columns.
Each move goes one cell right or one cell down. Return how many different paths
reach the bottom-right cell.

The answer in every test case is at most `2 * 10**9`.

### Example 1
**Input:** `m = 3, n = 7`  
**Output:** `28`

The grid below marks the start `S` and destination `D` (all cells are open):

| | | | | | | |
| --- | --- | --- | --- | --- | --- | --- |
| S | . | . | . | . | . | . |
| . | . | . | . | . | . | . |
| . | . | . | . | . | . | D |

### Example 2
**Input:** `m = 3, n = 2`  
**Output:** `3`  
**Explanation:** The move sequences are right-down-down, down-right-down, and down-down-right.

### Constraints
- `1 <= m, n <= 100`.

Source: [LeetCode](https://leetcode.com/problems/unique-paths/); [public statement mirror](https://leetcode.doocs.org/en/lc/62/).
