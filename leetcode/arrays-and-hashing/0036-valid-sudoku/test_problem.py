from random import Random

import pytest

from problem import Solution


EXAMPLE = ["53..7....", "6..195...", ".98....6.", "8...6...3", "4..8.3..1",
           "7...2...6", ".6....28.", "...419..5", "....8..79"]


def test_official_examples():
    board = [list(row) for row in EXAMPLE]
    assert Solution().isValidSudoku(board) is True
    board[0][0] = "8"
    assert Solution().isValidSudoku(board) is False


@pytest.mark.parametrize(("cells", "expected"), [
    ([], True), ([(0, 0, "1")], True),
    ([(0, 0, "1"), (0, 8, "1")], False),
    ([(0, 0, "1"), (8, 0, "1")], False),
    ([(0, 0, "1"), (1, 1, "1")], False),
    ([(7, 6, "9"), (8, 8, "9")], False),
    ([(0, 0, "1"), (3, 3, "1")], True),
    # Locally valid but impossible to complete: row 0 needs 9 at column 8.
    ([(0, c, str(c + 1)) for c in range(8)] + [(1, 8, "9")], True),
])
def test_independent_rules(cells, expected):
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
    rng = Random(36)
    solved = [[str((r * 3 + r // 3 + c) % 9 + 1) for c in range(9)] for r in range(9)]
    assert Solution().isValidSudoku(solved) is True
    for _ in range(150):
        board = [[v if rng.random() < 0.4 else "." for v in row] for row in solved]
        if rng.random() < 0.6:
            board[rng.randrange(9)][rng.randrange(9)] = str(rng.randrange(1, 10))
        assert Solution().isValidSudoku(board) is oracle(board)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
