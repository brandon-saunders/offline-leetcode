from itertools import product
import pytest

from problem import Solution


@pytest.mark.parametrize("original,expected", [
    ([[1,1,1],[1,0,1],[1,1,1]], [[1,0,1],[0,0,0],[1,0,1]]),
    ([[0,1,2,0],[3,4,5,2],[1,3,1,5]], [[0,0,0,0],[0,4,5,0],[0,3,1,0]]),
    ([[0]], [[0]]), ([[7]], [[7]]), ([[1,0,3]], [[0,0,0]]),
    ([[1],[0],[3]], [[0],[0],[0]]),
    ([[1,2],[0,4]], [[0,2],[0,0]]),
    ([[-2147483648,2147483647]], [[-2147483648,2147483647]]),
])
def test_examples_and_boundaries(original, expected):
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
    for rows, cols in [(2,3),(3,2),(3,3)]:
        for values in product((0,1), repeat=rows*cols):
            check([list(values[r*cols:(r+1)*cols]) for r in range(rows)])


def test_maximum_dimensions():
    matrix = [[1]*200 for _ in range(200)]
    matrix[100][99] = 0
    check(matrix)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
