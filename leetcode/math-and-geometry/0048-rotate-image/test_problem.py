import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_rotate(solver, matrix, expected, turns=1):
    """Rotate `matrix` in place `turns` times and check it equals `expected`, with every call returning None."""
    returned = []

    def run():
        for _ in range(turns):
            returned.append(solver.rotate(matrix))
        return matrix

    def valid(result):
        assert all(value is None for value in returned), "rotate must return None and modify matrix in place"
        assert result == expected, "matrix does not hold the rotated values"
        return True

    note = None if turns == 1 else f"after {turns} calls to rotate"
    check(run, expected, inputs={"matrix": matrix}, valid=valid, note=note)


@pytest.mark.parametrize("original,expected", [
    param([[1,2,3],[4,5,6],[7,8,9]], [[7,4,1],[8,5,2],[9,6,3]], id="example-1"),
    param([[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]],
          [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]], id="example-2"),
    param([[0]], [[0]], id="one-by-one"),
    param([[-1000,1000],[7,-9]], [[7,-1000],[-9,1000]], id="two-by-two-signed"),
])
def test_examples_and_boundaries(original, expected):
    """Examples and edge cases: the two LeetCode examples plus 1x1 and 2x2 matrices. The matrix must
    be rotated in place (the same list object) and rotate must return None."""
    check_rotate(Solution(), [row[:] for row in original], expected)


@pytest.mark.parametrize("n", range(1, 21))
def test_coordinate_mapping_and_four_turns(n):
    """Brute-force check: for every size n from 1 to 20, each cell (r, c) must land at (c, n - 1 - r),
    and four rotations in a row must restore the original matrix."""
    original = [[r*n+c-200 for c in range(n)] for r in range(n)]
    rotated = [[None] * n for _ in range(n)]
    for r in range(n):
        for c in range(n):
            rotated[c][n-1-r] = original[r][c]
    matrix = [row[:] for row in original]
    solver = Solution()
    check_rotate(solver, matrix, rotated)
    check_rotate(solver, matrix, original, turns=3)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
