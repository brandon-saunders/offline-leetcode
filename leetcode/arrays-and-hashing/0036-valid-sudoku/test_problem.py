from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


EXAMPLE = ["53..7....", "6..195...", ".98....6.", "8...6...3", "4..8.3..1",
           "7...2...6", ".6....28.", "...419..5", "....8..79"]


def test_official_examples():
    """Examples: the LeetCode board is valid (True); changing board[0][0] from "5" to "8" makes it
    invalid (False), since column 0 and the top-left box then hold two 8s.

    - Return the bool True or False, not a truthy value such as a set or None.
    - The box index is 3 * (r // 3) + c // 3; using r // 3 + c // 3 merges different boxes.
    - Skip "." cells; adding "." to the seen sets reports a duplicate on almost every board.
    """
    board = [list(row) for row in EXAMPLE]
    assert Solution().isValidSudoku(board) is True
    board[0][0] = "8"
    assert Solution().isValidSudoku(board) is False


@pytest.mark.parametrize(("cells", "expected"), [
    param([], True, id="empty-board", marks=hint("A board of only \".\" has no repeated digits, so it is valid.")),
    param([(0, 0, "1")], True, id="single-digit", marks=hint("One digit cannot conflict with anything.")),
    param([(0, 0, "1"), (0, 8, "1")], False, id="row-duplicate",
          marks=hint("Two 1s in row 0 at opposite ends, in different boxes; only the row check catches it.")),
    param([(0, 0, "1"), (8, 0, "1")], False, id="column-duplicate",
          marks=hint("Two 1s in column 0 at the top and bottom; only the column check catches it.")),
    param([(0, 0, "1"), (1, 1, "1")], False, id="box-duplicate",
          marks=hint("Two 1s in the top-left box, in different rows and columns; only the box check catches it.")),
    param([(7, 6, "9"), (8, 8, "9")], False, id="last-box-duplicate",
          marks=hint("Two 9s in the bottom-right box (box 8); a box index formula that is off for large r or c misses it.")),
    param([(0, 0, "1"), (3, 3, "1")], True, id="diagonal-boxes",
          marks=hint("Same digit in different rows, columns, and boxes is allowed.")),
    # Locally valid but impossible to complete: row 0 needs 9 at column 8.
    param([(0, c, str(c + 1)) for c in range(8)] + [(1, 8, "9")], True, id="valid-but-unsolvable",
          marks=hint("Row 0 can never be completed, but no rule is broken yet; only check for repeats, not solvability.")),
])
def test_independent_rules(cells, expected):
    """Edge cases: boards with one or two digits placed to test each rule alone: a row repeat, a column
    repeat, a box repeat, and boards that break no rule (including one that cannot be solved).

    - Keep three separate groups of 9 seen sets (rows, columns, boxes); one shared set reports false conflicts.
    - Check every cell, including row 8 and column 8; loops that stop at 8 instead of 9 miss the last row or column.
    - Do not try to solve the board; a valid partial board can still be unsolvable.
    """
    board = [["."] * 9 for _ in range(9)]
    for r, c, digit in cells:
        board[r][c] = digit
    assert Solution().isValidSudoku(board) is expected


def oracle(board):
    units = list(board) + [list(column) for column in zip(*board)]
    units += [[board[r + dr][c + dc] for dr in range(3) for dc in range(3)]
              for r in (0, 3, 6) for c in (0, 3, 6)]
    return all(len([v for v in unit if v != "."]) ==
               len({v for v in unit if v != "."}) for unit in units)


def test_generated_boards():
    """Brute-force check: a solved board plus 150 boards made by keeping about 40% of its cells and
    sometimes overwriting one cell with a random digit, compared against checking every row, column,
    and box for repeats. The Message line shows the board.

    - A fully filled valid board must return True; a check that flags 9 digits in one box is wrong.
    - The overwritten digit may repeat in its row, column, or box only; check all three for each cell.
    - Return True only after all 81 cells pass; returning inside the loop after the first row or box skips the rest.
    """
    rng = Random(36)
    solved = [[str((r * 3 + r // 3 + c) % 9 + 1) for c in range(9)] for r in range(9)]
    assert Solution().isValidSudoku(solved) is True
    for _ in range(150):
        board = [[v if rng.random() < 0.4 else "." for v in row] for row in solved]
        if rng.random() < 0.6:
            board[rng.randrange(9)][rng.randrange(9)] = str(rng.randrange(1, 10))
        assert Solution().isValidSudoku(board) is oracle(board), repr(board)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
