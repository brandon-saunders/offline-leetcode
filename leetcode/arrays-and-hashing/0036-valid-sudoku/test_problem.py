from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


EXAMPLE = ["53..7....", "6..195...", ".98....6.", "8...6...3", "4..8.3..1",
           "7...2...6", ".6....28.", "...419..5", "....8..79"]


def test_official_examples():
    """Examples: the LeetCode board is valid (True); changing board[0][0] from "5" to "8" makes it
    invalid (False), since column 0 and the top-left box then hold two 8s."""
    board = [list(row) for row in EXAMPLE]
    check_board(board, True)
    board[0][0] = "8"
    check_board(board, False)


def check_board(board, expected):
    check(lambda: Solution().isValidSudoku(board), expected, inputs={"board": board})


@pytest.mark.parametrize(("cells", "expected"), [
    param([], True, id="empty-board"),
    param([(0, 0, "1")], True, id="single-digit"),
    param([(0, 0, "1"), (0, 8, "1")], False, id="row-duplicate"),
    param([(0, 0, "1"), (8, 0, "1")], False, id="column-duplicate"),
    param([(0, 0, "1"), (1, 1, "1")], False, id="box-duplicate"),
    param([(7, 6, "9"), (8, 8, "9")], False, id="last-box-duplicate"),
    param([(0, 0, "1"), (3, 3, "1")], True, id="diagonal-boxes"),
    # Locally valid but impossible to complete: row 0 needs 9 at column 8.
    param([(0, c, str(c + 1)) for c in range(8)] + [(1, 8, "9")], True, id="valid-but-unsolvable"),
])
def test_independent_rules(cells, expected):
    """Edge cases: boards with one or two digits placed to test each rule alone: a row repeat, a column
    repeat, a box repeat, and boards that break no rule (including one that cannot be solved)."""
    board = [["."] * 9 for _ in range(9)]
    for r, c, digit in cells:
        board[r][c] = digit
    check_board(board, expected)


def oracle(board):
    units = list(board) + [list(column) for column in zip(*board)]
    units += [[board[r + dr][c + dc] for dr in range(3) for dc in range(3)]
              for r in (0, 3, 6) for c in (0, 3, 6)]
    return all(len([v for v in unit if v != "."]) ==
               len({v for v in unit if v != "."}) for unit in units)


def test_generated_boards():
    """Brute-force check: a solved board plus 150 boards made by keeping about 40% of its cells and
    sometimes overwriting one cell with a random digit, compared against checking every row, column,
    and box for repeats."""
    rng = Random(36)
    solved = [[str((r * 3 + r // 3 + c) % 9 + 1) for c in range(9)] for r in range(9)]
    check_board(solved, True)
    for _ in range(150):
        board = [[v if rng.random() < 0.4 else "." for v in row] for row in solved]
        if rng.random() < 0.6:
            board[rng.randrange(9)][rng.randrange(9)] = str(rng.randrange(1, 10))
        check_board(board, oracle(board))


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
