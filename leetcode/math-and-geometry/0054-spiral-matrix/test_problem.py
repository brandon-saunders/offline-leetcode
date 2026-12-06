import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize("matrix,expected", [
    param([[1,2,3],[4,5,6],[7,8,9]], [1,2,3,6,9,8,7,4,5], id="example-1"),
    param([[1,2,3,4],[5,6,7,8],[9,10,11,12]], [1,2,3,4,8,12,11,10,9,5,6,7], id="example-2"),
    param([[-100]], [-100], id="one-cell"),
    param([[1,2,3,4]], [1,2,3,4], id="single-row"),
    param([[1],[2],[3],[4]], [1,2,3,4], id="single-column"),
    param([[1,2],[3,4]], [1,2,4,3], id="two-by-two"),
    param([[0,0,0],[0,0,0]], [0]*6, id="two-rows-zeros"),
])
def test_examples_and_thin_rectangles(matrix, expected):
    """Examples and edge cases: the two LeetCode examples plus a single cell, a single row, a single
    column, a 2x2, and a 2x3 of zeros."""
    check(lambda: Solution().spiralOrder(matrix), expected, inputs={"matrix": matrix})


def walk_oracle(matrix):
    rows, cols = len(matrix), len(matrix[0])
    directions = [(0,1),(1,0),(0,-1),(-1,0)]
    seen = set()
    r = c = d = 0
    result = []
    for _ in range(rows*cols):
        result.append(matrix[r][c])
        seen.add((r,c))
        dr, dc = directions[d]
        nr, nc = r+dr, c+dc
        if not (0 <= nr < rows and 0 <= nc < cols) or (nr,nc) in seen:
            d = (d+1) % 4
            dr, dc = directions[d]
        r, c = r+dr, c+dc
    return result


def test_all_dimensions():
    """Brute-force check: every shape from 1x1 to 10x10, compared against a step-by-step walk that
    turns right at a wall or a visited cell."""
    for rows in range(1, 11):
        for cols in range(1, 11):
            matrix = [[r*cols+c-50 for c in range(cols)] for r in range(rows)]
            expected = walk_oracle(matrix)
            check(lambda: Solution().spiralOrder(matrix), expected, inputs={"matrix": matrix})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
