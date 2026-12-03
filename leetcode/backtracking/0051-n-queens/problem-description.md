# 51. N-Queens

Hard

Place `n` queens on an `n` by `n` chessboard so that no two attack each other. Queens attack along their row, column, and both diagonal directions.

Return every distinct valid board, in any order. Represent a board as `n` strings of length `n`, using `Q` for a queen and `.` for an empty square.

### Example 1
**Input:** `n = 4`  
**Output:** `[[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]`  
**Explanation:** These are the two valid four-queen boards. Rows below show the same two boards without requiring an image.

| Row | First board | Second board |
| --- | --- | --- |
| 1 | `.Q..` | `..Q.` |
| 2 | `...Q` | `Q...` |
| 3 | `Q...` | `...Q` |
| 4 | `..Q.` | `.Q..` |

### Example 2
**Input:** `n = 1`  
**Output:** `[["Q"]]`

## Constraints

- `1 <= n <= 9`.

## Source

Statement and examples verified against [LeetCode](https://leetcode.com/problems/n-queens/) via the [public statement mirror](https://leetcode.doocs.org/en/lc/51/).
