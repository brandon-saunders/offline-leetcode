from itertools import product
import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("original,expected", [
    param([[1,1,1],[1,0,1],[1,1,1]], [[1,0,1],[0,0,0],[1,0,1]], id="example-1"),
    param([[0,1,2,0],[3,4,5,2],[1,3,1,5]], [[0,0,0,0],[0,4,5,0],[0,3,1,0]], id="example-2"),
    param([[0]], [[0]], id="single-zero", marks=hint("A 1x1 zero stays 0.")),
    param([[7]], [[7]], id="single-nonzero", marks=hint("No zeros means nothing changes.")),
    param([[1,0,3]], [[0,0,0]], id="single-row", marks=hint("One row with a zero: the whole row becomes 0.")),
    param([[1],[0],[3]], [[0],[0],[0]], id="single-column", marks=hint("One column with a zero: the whole column becomes 0.")),
    param([[1,2],[0,4]], [[0,2],[0,0]], id="zero-in-first-column", marks=hint("A zero in the first column clears column 0 and its row, but not row 0's other cell (2 stays).")),
    param([[-2147483648,2147483647]], [[-2147483648,2147483647]], id="int-limits", marks=hint("No zeros here; a sentinel value like -2**31 or 2**31 - 1 used as a marker would corrupt real data.")),
])
def test_examples_and_boundaries(original, expected):
    """Examples and edge cases: the two LeetCode examples plus 1x1, single-row, single-column, and
    32-bit-limit matrices. The matrix must change in place and setZeroes must return None.

    - Zeroing cells during the scan makes new zeros spread to other rows and columns. Record which rows and columns to clear first, then clear them.
    - With first-row/first-column markers, save whether row 0 and column 0 had a zero before writing markers, and clear them last.
    - matrix[0][0] cannot mark both row 0 and column 0; keep a separate flag for one of them.
    """
    matrix = [row[:] for row in original]
    alias = matrix
    assert Solution().setZeroes(matrix) is None
    assert alias == expected


def check(original):
    zeros = [(r,c) for r,row in enumerate(original) for c,v in enumerate(row) if v == 0]
    expected = [[0 if any(r == zr or c == zc for zr,zc in zeros) else value
                 for c,value in enumerate(row)] for r,row in enumerate(original)]
    matrix = [row[:] for row in original]
    assert Solution().setZeroes(matrix) is None
    assert matrix == expected


def test_exhaustive_zero_patterns():
    """Brute-force check: every 0/1 pattern on 2x3, 3x2 and 3x3 grids, compared against clearing each
    row and column that held a zero in the original matrix.

    - Patterns with a zero only in row 0 or only in column 0 catch marker bugs. Check the clear_top and clear_left flags.
    - Clear the first row and column after the interior pass; clearing them first wipes out the markers.
    - Decide what to clear from the zeros in the original matrix, not from zeros your own code wrote earlier in the pass.
    """
    for rows, cols in [(2,3),(3,2),(3,3)]:
        for values in product((0,1), repeat=rows*cols):
            check([list(values[r*cols:(r+1)*cols]) for r in range(rows)])


def test_maximum_dimensions():
    """Performance: a 200x200 matrix with one zero at (100, 99); row 100 and column 99 become 0.

    - Clearing a full row and column for each zero while scanning is O(m * n * (m + n)). Mark first, then clear in one more pass.
    - Only one row and one column should be zero; anything more means markers spread during the scan.
    """
    matrix = [[1]*200 for _ in range(200)]
    matrix[100][99] = 0
    check(matrix)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
