# 130. Surrounded Regions

Medium

Modify `board` **in place** to capture every surrounded region of `"O"` cells.
A region consists of cells connected through horizontal or vertical neighbors.
It is surrounded exactly when none of its cells touches a board edge.
Replace all cells in such regions with `"X"`; leave other cells unchanged. Return nothing.

## Examples

### Example 1
**Input:** `board = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]`

**Output (mutated board):** `[["X","X","X","X"],["X","X","X","X"],["X","X","X","X"],["X","O","X","X"]]`

The following table shows each row before and after; the bottom-edge `O` survives.

| Row | Before | After |
| ---: | --- | --- |
| 0 | `XXXX` | `XXXX` |
| 1 | `XOOX` | `XXXX` |
| 2 | `XXOX` | `XXXX` |
| 3 | `XOXX` | `XOXX` |

### Example 2
**Input:** `board = [["X"]]`

**Output (mutated board):** `[["X"]]`

## Constraints

- `m == len(board)` and `n == len(board[i])`.
- `1 <= m, n <= 200`.
- Each cell is `"X"` or `"O"`.

---

Sources: [LeetCode](https://leetcode.com/problems/surrounded-regions/) · [public statement mirror](https://leetcode.doocs.org/en/lc/130/). Statement and examples verified against the pinned public mirror.
