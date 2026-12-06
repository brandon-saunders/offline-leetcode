from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("rows,expected", [
    param(["11110", "11010", "11000", "00000"], 1, id="example-1"),
    param(["11000", "11000", "00100", "00011"], 3, id="example-2"),
    param(["0"], 0, id="single-water", marks=hint("One water cell has no island.")),
    param(["1"], 1, id="single-land", marks=hint("One land cell is one island.")),
    param(["10101"], 3, id="one-row", marks=hint("A single row with three land cells split by water is 3 islands.")),
    param(["1", "0", "1", "1"], 2, id="one-column",
          marks=hint("A single column: the top cell alone, then the bottom two joined vertically, so 2.")),
    param(["101", "010", "101"], 5, id="diagonals-only",
          marks=hint("Cells that touch only at corners are separate islands, so the X shape is 5, not 1.")),
    param(["111", "101", "111"], 1, id="ring", marks=hint("A ring of land around one water cell is still 1 island.")),
    param(["101", "111", "101"], 1, id="h-shape",
          marks=hint("The middle row joins both columns, so the H shape is 1 island.")),
])
def test_examples_and_shapes(rows, expected):
    """Examples and edge cases: the two LeetCode examples plus single cells, a single row, a single
    column, corner-only contact, a ring, and an H shape.

    - Land connects only up, down, left, and right. Including diagonal neighbors merges the X shape into 1.
    - Cells are the strings "1" and "0", not ints. Comparing with == 1 never matches, so every grid counts 0.
    - Mark each cell visited when you push it, and check the bounds before reading grid[r][c] at the edges.
    """
    assert Solution().numIslands([list(row) for row in rows]) == expected


def partition_oracle(grid):
    # Merge tiny sets for each adjacent pair of land cells.
    groups = [{(r, c)} for r, row in enumerate(grid) for c, value in enumerate(row) if value == "1"]
    for r, row in enumerate(grid):
        for c, value in enumerate(row):
            if value != "1":
                continue
            for nr, nc in ((r + 1, c), (r, c + 1)):
                if nr < len(grid) and nc < len(row) and grid[nr][nc] == "1":
                    first = next(group for group in groups if (r, c) in group)
                    second = next(group for group in groups if (nr, nc) in group)
                    if first is not second:
                        first.update(second)
                        groups.remove(second)
    return len(groups)


def test_all_three_by_three_maps():
    """Brute-force check: all 512 grids of size 3x3, compared against merging sets of adjacent land cells.
    The Message line shows the grid that broke, one string per row.

    - Count +1 only when the outer scan finds an unvisited "1", then flood-fill that whole island before moving on.
    - A count that is too high usually means the flood fill skips a direction (often up or left), so one island is found twice.
    - A count that is too low usually means diagonal cells are treated as connected.
    """
    for cells in product("01", repeat=9):
        grid = [list(cells[r:r + 3]) for r in range(0, 9, 3)]
        expected = partition_oracle(grid)
        assert Solution().numIslands(grid) == expected, repr(["".join(cells[r:r + 3]) for r in range(0, 9, 3)])


def test_maximum_solid_land():
    """Performance: a 300x300 grid of all land, which is 1 island of 90,000 cells.

    - Recursive DFS on 90,000 connected cells can exceed Python's recursion limit or stack; use an explicit stack or a deque.
    - Mark cells as visited when pushed. Marking on pop lets the same cell be pushed up to 4 times.
    """
    assert Solution().numIslands([["1"] * 300 for _ in range(300)]) == 1


def test_maximum_checkerboard():
    """Performance: a 300x300 checkerboard, where every land cell is its own island; the answer is 45,000.

    - Each island is one cell, so the setup for each search must be O(1). Allocating a new visited grid per island is O((mn)^2).
    - Diagonal neighbors must not connect; with them this grid would be 1 island.
    """
    grid = [[str((r + c) % 2) for c in range(300)] for r in range(300)]
    assert Solution().numIslands(grid) == 45000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
