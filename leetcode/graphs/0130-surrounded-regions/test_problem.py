from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_board(board, expected):
    """Run solve on board and require it to return None and leave board equal to expected."""
    returned = []

    def run():
        returned.append(Solution().solve(board))
        return board

    def valid(result):
        assert returned[0] is None, "solve must return None and modify board in place"
        assert result == expected, "the board after solve does not match the expected board"
        return True

    check(run, expected, inputs={"board": board}, valid=valid)


def check_rows(rows, expected):
    check_board([list(row) for row in rows], [list(row) for row in expected])


@pytest.mark.parametrize("rows,expected", [
    param(["XXXX", "XOOX", "XXOX", "XOXX"], ["XXXX", "XXXX", "XXXX", "XOXX"], id="example-1"),
    param(["X"], ["X"], id="example-2"),
    param(["O"], ["O"], id="single-o"),
    param(["OOOO"], ["OOOO"], id="one-row"),
    param(["O", "X", "O", "O"], ["O", "X", "O", "O"], id="one-column"),
    param(["OXX", "XOX", "XXO"], ["OXX", "XXX", "XXO"], id="diagonal-not-connected"),
    param(["XXOXX", "XOOOX", "XXOXX", "XXXXX"], ["XXOXX", "XOOOX", "XXOXX", "XXXXX"], id="plus-touches-border"),
    param(["XXXXX", "XOOOX", "XOXOX", "XOOOX", "XXXXX"], ["XXXXX"] * 5, id="enclosed-ring"),
])
def test_examples_and_shapes(rows, expected):
    """Examples and edge cases: the two LeetCode examples plus 1-row, 1-column, diagonal, border-touching,
    and fully enclosed shapes. The board must be changed in place and solve must return None."""
    check_rows(rows, expected)


def component_oracle(board):
    # Classify whole components, rather than searching inward from the boundary.
    rows, columns = len(board), len(board[0])
    remaining = {(r, c) for r in range(rows) for c in range(columns) if board[r][c] == "O"}
    answer = [row[:] for row in board]
    while remaining:
        component = {remaining.pop()}
        while True:
            adjacent = {cell for cell in remaining
                        if any(abs(cell[0] - r) + abs(cell[1] - c) == 1 for r, c in component)}
            if not adjacent:
                break
            component |= adjacent
            remaining -= adjacent
        if not any(r in (0, rows - 1) or c in (0, columns - 1) for r, c in component):
            for r, c in component:
                answer[r][c] = "X"
    return answer


def test_all_three_by_three_boards():
    """Brute-force check: all 512 boards of size 3x3, compared against classifying each O region by whether
    any of its cells lies on the border."""
    for cells in product("XO", repeat=9):
        board = [list(cells[r:r + 3]) for r in range(0, 9, 3)]
        expected = component_oracle(board)
        check_board(board, expected)


def test_maximum_connected_region():
    """Performance: a 200x200 board of all O. It touches the border, so nothing changes."""
    check_board([["O"] * 200 for _ in range(200)], [["O"] * 200 for _ in range(200)])


def test_large_enclosed_region():
    """Performance: a 200x200 board with an X frame around a 198x198 block of O. The block is enclosed, so
    every cell becomes X."""
    board = [["X"] * 200] + [["X"] + ["O"] * 198 + ["X"] for _ in range(198)] + [["X"] * 200]
    check_board(board, [["X"] * 200 for _ in range(200)])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
