# 200. Number of Islands

Medium

Count the islands in a rectangular grid of `"1"` (land) and `"0"` (water).
Land belongs to the same island when connected horizontally or vertically, not diagonally. Water surrounds the outside of the grid.

## Examples

### Example 1
**Input:** `grid = [["1","1","1","1","0"],["1","1","0","1","0"],["1","1","0","0","0"],["0","0","0","0","0"]]`

**Output:** `1`

### Example 2
**Input:** `grid = [["1","1","0","0","0"],["1","1","0","0","0"],["0","0","1","0","0"],["0","0","0","1","1"]]`

**Output:** `3`

**Explanation:** The upper-left block, the single cell at `(2,2)`, and the pair at the bottom right are separate islands.

## Constraints

- `m == len(grid)` and `n == len(grid[i])`.
- `1 <= m, n <= 300`.
- Each cell is `"0"` or `"1"`.

---

Sources: [LeetCode](https://leetcode.com/problems/number-of-islands/) · [public statement mirror](https://leetcode.doocs.org/en/lc/200/). Statement and examples verified against the pinned public mirror.
