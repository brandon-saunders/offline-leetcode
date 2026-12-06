from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


def check(rows, expected):
    board = [list(row) for row in rows]
    original = board
    assert Solution().solve(board) is None
    assert board is original
    assert board == [list(row) for row in expected]


@pytest.mark.parametrize("rows,expected", [
    param(["XXXX", "XOOX", "XXOX", "XOXX"], ["XXXX", "XXXX", "XXXX", "XOXX"], id="example-1"),
    param(["X"], ["X"], id="example-2"),
    param(["O"], ["O"], id="single-o", marks=hint("A lone O is on the border, so it stays.")),
    param(["OOOO"], ["OOOO"], id="one-row",
          marks=hint("Every cell of a single row is on the border, so nothing flips.")),
    param(["O", "X", "O", "O"], ["O", "X", "O", "O"], id="one-column",
          marks=hint("Every cell of a single column is on the border, so nothing flips.")),
    param(["OXX", "XOX", "XXO"], ["OXX", "XXX", "XXO"], id="diagonal-not-connected",
          marks=hint("Diagonal cells are not connected. The center O is enclosed and flips; the corner Os stay.")),
    param(["XXOXX", "XOOOX", "XXOXX", "XXXXX"], ["XXOXX", "XOOOX", "XXOXX", "XXXXX"], id="plus-touches-border",
          marks=hint("The plus-shaped region reaches the top border at (0, 2), so every O in it stays.")),
    param(["XXXXX", "XOOOX", "XOXOX", "XOOOX", "XXXXX"], ["XXXXX"] * 5, id="enclosed-ring",
          marks=hint("A ring of O around an X never touches the border, so the whole ring flips.")),
])
def test_examples_and_shapes(rows, expected):
    """Examples and edge cases: the two LeetCode examples plus 1-row, 1-column, diagonal, border-touching,
    and fully enclosed shapes. The board must be changed in place and solve must return None.

    - An O survives only if its 4-directional region touches the border. Start the search from every border O, on all four edges.
    - Mark border-reachable cells with a temporary value, flip the remaining O to X, then restore the marked cells to O.
    - Modify board in place. Reassigning board = [...] or returning a new grid leaves the caller's board unchanged.
    """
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
    """Brute-force check: all 512 boards of size 3x3, compared against classifying each O region by whether
    any of its cells lies on the border. The Message line shows the starting board, one string per row.

    - On a 3x3 board only the center can flip, and only when its four neighbors (up, down, left, right) are X or not connected to the border.
    - If the center flips when it touches a border O, the search did not spread from the border cells or skipped one edge.
    - Diagonal neighbors do not connect cells; search only the four orthogonal directions.
    """
    for cells in product("XO", repeat=9):
        board = [list(cells[r:r + 3]) for r in range(0, 9, 3)]
        expected = component_oracle(board)
        assert Solution().solve(board) is None
        assert board == expected, repr(["".join(cells[r:r + 3]) for r in range(0, 9, 3)])


def test_maximum_connected_region():
    """Performance: a 200x200 board of all O. It touches the border, so nothing changes.

    - Recursive DFS on 40,000 connected cells can hit Python's recursion limit; use an explicit stack or a deque.
    - Searching inward from every interior O separately is O((mn)^2); start from the border once and mark cells as you go.
    """
    board = [["O"] * 200 for _ in range(200)]
    assert Solution().solve(board) is None
    assert board == [["O"] * 200 for _ in range(200)]


def test_large_enclosed_region():
    """Performance: a 200x200 board with an X frame around a 198x198 block of O. The block is enclosed, so
    every cell becomes X.

    - The border has no O, so the border search marks nothing and the final sweep must flip all 39,204 interior cells.
    - A per-region search that checks "touches the border" by walking the region again for each cell is too slow here.
    """
    board = [["X"] * 200] + [["X"] + ["O"] * 198 + ["X"] for _ in range(198)] + [["X"] * 200]
    assert Solution().solve(board) is None
    assert board == [["X"] * 200 for _ in range(200)]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
