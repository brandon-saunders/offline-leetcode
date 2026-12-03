import pytest

from problem import Solution


@pytest.mark.parametrize("matrix,expected", [
    ([[1,2,3],[4,5,6],[7,8,9]], [1,2,3,6,9,8,7,4,5]),
    ([[1,2,3,4],[5,6,7,8],[9,10,11,12]], [1,2,3,4,8,12,11,10,9,5,6,7]),
    ([[-100]], [-100]), ([[1,2,3,4]], [1,2,3,4]),
    ([[1],[2],[3],[4]], [1,2,3,4]), ([[1,2],[3,4]], [1,2,4,3]),
    ([[0,0,0],[0,0,0]], [0]*6),
])
def test_examples_and_thin_rectangles(matrix, expected):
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
    for rows in range(1, 11):
        for cols in range(1, 11):
            matrix = [[r*cols+c-50 for c in range(cols)] for r in range(rows)]
            expected = walk_oracle(matrix)
            assert Solution().spiralOrder(matrix) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
