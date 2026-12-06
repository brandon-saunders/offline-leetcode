import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("matrix,expected", [
    param([[1,2,3],[4,5,6],[7,8,9]], [1,2,3,6,9,8,7,4,5], id="example-1"),
    param([[1,2,3,4],[5,6,7,8],[9,10,11,12]], [1,2,3,4,8,12,11,10,9,5,6,7], id="example-2"),
    param([[-100]], [-100], id="one-cell", marks=hint("A single cell is read once and the loop must stop.")),
    param([[1,2,3,4]], [1,2,3,4], id="single-row", marks=hint("One row: after the top edge, the bottom edge must not read the same row backwards.")),
    param([[1],[2],[3],[4]], [1,2,3,4], id="single-column", marks=hint("One column: after the right edge, the left edge must not read the column again upwards.")),
    param([[1,2],[3,4]], [1,2,4,3], id="two-by-two", marks=hint("One full ring with no inner cells.")),
    param([[0,0,0],[0,0,0]], [0]*6, id="two-rows-zeros", marks=hint("Two rows: the answer has exactly 6 values; any extra value means a cell was read twice.")),
])
def test_examples_and_thin_rectangles(matrix, expected):
    """Examples and edge cases: the two LeetCode examples plus a single cell, a single row, a single
    column, a 2x2, and a 2x3 of zeros.

    - After the top row and right column, check top <= bottom before the bottom row and left <= right before the left column. Without those guards a lone row or column is read twice.
    - Boundaries are inclusive: walk range(left, right + 1), then shrink the boundary for that edge by 1.
    - Using matrix values as a visited marker breaks here because the inputs contain 0 and negatives.
    """
    assert Solution().spiralOrder(matrix) == expected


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
    turns right at a wall or a visited cell.

    - Shapes where the last layer is one row or one column (rows != cols) are the usual failures. Check the top <= bottom and left <= right guards.
    - The output must hold exactly rows * cols values; an extra or missing value means an edge range is off by one.
    - In a direction-turning walk, turn when the next cell is out of bounds or already visited, then step in the new direction.
    """
    for rows in range(1, 11):
        for cols in range(1, 11):
            matrix = [[r*cols+c-50 for c in range(cols)] for r in range(rows)]
            expected = walk_oracle(matrix)
            assert Solution().spiralOrder(matrix) == expected, repr((rows, cols))


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
