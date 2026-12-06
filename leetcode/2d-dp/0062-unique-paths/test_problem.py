from math import comb

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("m", "n", "expected"), [
    param(3, 7, 28, id="example-1"),
    param(3, 2, 3, id="example-2"),
    param(1, 1, 1, id="single-cell", marks=hint("Start is the finish: one path with no moves.")),
    param(1, 100, 1, id="single-row", marks=hint("One row: only moves to the right, so one path.")),
    param(100, 1, 1, id="single-column", marks=hint("One column: only moves down, so one path.")),
    param(2, 100, 100, id="two-rows", marks=hint("Choose which of the 100 columns to move down in.")),
    param(100, 2, 100, id="two-columns", marks=hint("Choose which of the 100 rows to move right in.")),
    param(17, 17, 601080390, id="large-square", marks=hint("C(32, 16). Recursion without memo is far too slow here.")),
])
def test_examples_and_boundaries(m, n, expected):
    """Examples and edge cases: the two LeetCode examples plus a single cell, single rows and columns,
    two-wide grids, and a 17 x 17 grid.

    - The first row and first column are all 1. Starting them at 0 makes every count 0.
    - ways[r][c] = ways[r - 1][c] + ways[r][c - 1]. Check that m is rows and n is columns, and the answer is the bottom-right cell.
    - Recursion without memo is exponential on 17 x 17. If you use C(m + n - 2, m - 1), use integer math, not floats.
    """
    assert Solution().uniquePaths(m, n) == expected


def test_small_dimensions_by_move_positions():
    """Brute-force check: every grid from 1 x 1 to 10 x 10, compared against C(m + n - 2, m - 1), the
    number of ways to place the down moves. The Message line shows (m, n).

    - If only grids with m = 1 or n = 1 fail, the first row or column is not set to 1.
    - If non-square grids fail but square ones pass, m and n are swapped somewhere in the table size or loop bounds.
    """
    solver = Solution()
    for m in range(1, 11):
        for n in range(1, 11):
            # Choose which moves are downward among all required moves.
            assert solver.uniquePaths(m, n) == comb(m + n - 2, m - 1), repr((m, n))


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
