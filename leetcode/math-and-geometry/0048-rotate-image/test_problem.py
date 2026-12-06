import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("original,expected", [
    param([[1,2,3],[4,5,6],[7,8,9]], [[7,4,1],[8,5,2],[9,6,3]], id="example-1"),
    param([[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]],
          [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]], id="example-2"),
    param([[0]], [[0]], id="one-by-one", marks=hint("A 1x1 matrix is unchanged; loops must not index past row 0.")),
    param([[-1000,1000],[7,-9]], [[7,-1000],[-9,1000]], id="two-by-two-signed", marks=hint("Smallest even size: one 4-cycle and no center cell. Values at the limits must move unchanged.")),
])
def test_examples_and_boundaries(original, expected):
    """Examples and edge cases: the two LeetCode examples plus 1x1 and 2x2 matrices. The matrix must
    be rotated in place (the same list object) and rotate must return None.

    - Building a new matrix and rebinding `matrix = ...` leaves the caller's list unchanged. Write into matrix[r][c] or use matrix[:] = ....
    - Transpose then reverse each row gives clockwise. Reversing the row order instead gives counterclockwise.
    - When transposing, swap only cells with c > r; swapping every pair undoes the transpose.
    """
    matrix = [row[:] for row in original]
    alias = matrix
    assert Solution().rotate(matrix) is None
    assert alias == expected


@pytest.mark.parametrize("n", range(1, 21))
def test_coordinate_mapping_and_four_turns(n):
    """Brute-force check: for every size n from 1 to 20, each cell (r, c) must land at (c, n - 1 - r),
    and four rotations in a row must restore the original matrix.

    - Odd sizes have a center cell and even sizes do not. In a layer-by-layer swap, loop over n // 2 layers and stop each layer one cell short of its end.
    - If only some sizes fail, check the inner loop bounds of the transpose or the 4-way swap.
    - Returning a new matrix instead of mutating the argument fails the in-place check.
    """
    original = [[r*n+c-200 for c in range(n)] for r in range(n)]
    matrix = [row[:] for row in original]
    solver = Solution()
    assert solver.rotate(matrix) is None
    for r in range(n):
        for c in range(n):
            assert matrix[c][n-1-r] == original[r][c]
    for _ in range(3):
        assert solver.rotate(matrix) is None
    assert matrix == original


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
