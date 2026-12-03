from itertools import product

import pytest

from problem import Solution


def check(rows, expected):
    board = [list(row) for row in rows]
    original = board
    assert Solution().solve(board) is None
    assert board is original
    assert board == [list(row) for row in expected]


@pytest.mark.parametrize("rows,expected", [
    (["XXXX", "XOOX", "XXOX", "XOXX"], ["XXXX", "XXXX", "XXXX", "XOXX"]),
    (["X"], ["X"]),
    (["O"], ["O"]),
    (["OOOO"], ["OOOO"]),
    (["O", "X", "O", "O"], ["O", "X", "O", "O"]),
    (["OXX", "XOX", "XXO"], ["OXX", "XXX", "XXO"]),
    (["XXOXX", "XOOOX", "XXOXX", "XXXXX"], ["XXOXX", "XOOOX", "XXOXX", "XXXXX"]),
    (["XXXXX", "XOOOX", "XOXOX", "XOOOX", "XXXXX"], ["XXXXX"] * 5),
])
def test_examples_and_shapes(rows, expected):
    check(rows, expected)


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
    for cells in product("XO", repeat=9):
        board = [list(cells[r:r + 3]) for r in range(0, 9, 3)]
        expected = component_oracle(board)
        assert Solution().solve(board) is None
        assert board == expected


def test_maximum_connected_region():
    board = [["O"] * 200 for _ in range(200)]
    assert Solution().solve(board) is None
    assert board == [["O"] * 200 for _ in range(200)]


def test_large_enclosed_region():
    board = [["X"] * 200] + [["X"] + ["O"] * 198 + ["X"] for _ in range(198)] + [["X"] * 200]
    assert Solution().solve(board) is None
    assert board == [["X"] * 200 for _ in range(200)]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
