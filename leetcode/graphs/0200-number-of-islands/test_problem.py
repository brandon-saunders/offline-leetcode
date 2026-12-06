from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_islands(grid, expected):
    check(lambda: Solution().numIslands(grid), expected, inputs={"grid": grid})


@pytest.mark.parametrize("rows,expected", [
    param(["11110", "11010", "11000", "00000"], 1, id="example-1"),
    param(["11000", "11000", "00100", "00011"], 3, id="example-2"),
    param(["0"], 0, id="single-water"),
    param(["1"], 1, id="single-land"),
    param(["10101"], 3, id="one-row"),
    param(["1", "0", "1", "1"], 2, id="one-column"),
    param(["101", "010", "101"], 5, id="diagonals-only"),
    param(["111", "101", "111"], 1, id="ring"),
    param(["101", "111", "101"], 1, id="h-shape"),
])
def test_examples_and_shapes(rows, expected):
    """Examples and edge cases: the two LeetCode examples plus single cells, a single row, a single
    column, corner-only contact, a ring, and an H shape."""
    check_islands([list(row) for row in rows], expected)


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
    """Brute-force check: all 512 grids of size 3x3, compared against merging sets of adjacent land cells."""
    for cells in product("01", repeat=9):
        grid = [list(cells[r:r + 3]) for r in range(0, 9, 3)]
        expected = partition_oracle(grid)
        check_islands(grid, expected)


def test_maximum_solid_land():
    """Performance: a 300x300 grid of all land, which is 1 island of 90,000 cells."""
    check_islands([["1"] * 300 for _ in range(300)], 1)


def test_maximum_checkerboard():
    """Performance: a 300x300 checkerboard, where every land cell is its own island; the answer is 45,000."""
    grid = [[str((r + c) % 2) for c in range(300)] for r in range(300)]
    check_islands(grid, 45000)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
