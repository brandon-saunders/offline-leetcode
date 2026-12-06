from itertools import product
import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_set_zeroes(original, expected):
    matrix = [row[:] for row in original]
    returned = []

    def run():
        returned.append(Solution().setZeroes(matrix))
        return matrix

    def valid(result):
        assert returned[0] is None, "setZeroes must return None and modify matrix in place"
        assert result == expected, "matrix does not hold the expected values"
        return True

    check(run, expected, inputs={"matrix": original}, valid=valid)


@pytest.mark.parametrize("original,expected", [
    param([[1,1,1],[1,0,1],[1,1,1]], [[1,0,1],[0,0,0],[1,0,1]], id="example-1"),
    param([[0,1,2,0],[3,4,5,2],[1,3,1,5]], [[0,0,0,0],[0,4,5,0],[0,3,1,0]], id="example-2"),
    param([[0]], [[0]], id="single-zero"),
    param([[7]], [[7]], id="single-nonzero"),
    param([[1,0,3]], [[0,0,0]], id="single-row"),
    param([[1],[0],[3]], [[0],[0],[0]], id="single-column"),
    param([[1,2],[0,4]], [[0,2],[0,0]], id="zero-in-first-column"),
    param([[-2147483648,2147483647]], [[-2147483648,2147483647]], id="int-limits"),
])
def test_examples_and_boundaries(original, expected):
    """Examples and edge cases: the two LeetCode examples plus 1x1, single-row, single-column, and
    32-bit-limit matrices. The matrix must change in place and setZeroes must return None."""
    check_set_zeroes(original, expected)


def check_case(original):
    zeros = [(r,c) for r,row in enumerate(original) for c,v in enumerate(row) if v == 0]
    expected = [[0 if any(r == zr or c == zc for zr,zc in zeros) else value
                 for c,value in enumerate(row)] for r,row in enumerate(original)]
    check_set_zeroes(original, expected)


def test_exhaustive_zero_patterns():
    """Brute-force check: every 0/1 pattern on 2x3, 3x2 and 3x3 grids, compared against clearing each
    row and column that held a zero in the original matrix."""
    for rows, cols in [(2,3),(3,2),(3,3)]:
        for values in product((0,1), repeat=rows*cols):
            check_case([list(values[r*cols:(r+1)*cols]) for r in range(rows)])


def test_maximum_dimensions():
    """Performance: a 200x200 matrix with one zero at (100, 99); row 100 and column 99 become 0."""
    matrix = [[1]*200 for _ in range(200)]
    matrix[100][99] = 0
    check_case(matrix)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
