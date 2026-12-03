# 36. Valid Sudoku

Medium

Decide whether the filled cells of a 9-by-9 Sudoku board obey all three rules:

- No digit repeats in a row.
- No digit repeats in a column.
- No digit repeats in any of the nine aligned 3-by-3 boxes.

Cells contain strings: a digit from `"1"` through `"9"`, or `"."` for an empty cell. Ignore empty cells. A valid partial board need not have a possible completion; do not solve the puzzle.

### Example 1
**Input:** `board` is the following grid. Each table entry is one string cell.

| | | | | | | | | |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 3 | . | . | 7 | . | . | . | . |
| 6 | . | . | 1 | 9 | 5 | . | . | . |
| . | 9 | 8 | . | . | . | . | 6 | . |
| 8 | . | . | . | 6 | . | . | . | 3 |
| 4 | . | . | 8 | . | 3 | . | . | 1 |
| 7 | . | . | . | 2 | . | . | . | 6 |
| . | 6 | . | . | . | . | 2 | 8 | . |
| . | . | . | 4 | 1 | 9 | . | . | 5 |
| . | . | . | . | 8 | . | . | 7 | 9 |

**Output:** `true`

### Example 2
**Input:** The same `board` as Example 1 except `board[0][0] = "8"` instead of `"5"`.  
**Output:** `false`  
**Explanation:** The upper-left box contains two 8s (at `(0,0)` and `(2,2)`).

## Constraints

- `len(board) == 9`
- Every row has length 9.
- Each cell is `"."` or one of `"1"` through `"9"`.

---

Sources: [LeetCode](https://leetcode.com/problems/valid-sudoku/); [public statement mirror](https://leetcode.doocs.org/en/lc/36/).
