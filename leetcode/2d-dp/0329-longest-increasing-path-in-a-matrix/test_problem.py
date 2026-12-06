from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("matrix", "expected"), [
    param([[9, 9, 4], [6, 6, 8], [2, 1, 1]], 4, id="example-1"),
    param([[3, 4, 5], [3, 2, 6], [2, 2, 1]], 4, id="example-2"),
    param([[1]], 1, id="example-3"),
    param([[0]], 1, id="single-zero"),
    param([[2**31 - 1]], 1, id="single-max-value"),
    param([[7, 7], [7, 7]], 1, id="all-equal"),
    param([[1, 100], [100, 2]], 2, id="no-diagonals"),
    param([[1, 5, 2, 3]], 2, id="single-row"),
    param([[4], [3], [2], [1]], 4, id="single-column"),
    param([[0, 2**31 - 1]], 2, id="value-extremes"),
])
def test_examples_and_boundaries(matrix, expected):
    """Examples and edge cases: the three LeetCode examples plus single cells, equal values, no diagonal
    moves, a single row or column, and extreme values."""
    check(lambda: Solution().longestIncreasingPath(matrix), expected, inputs={"matrix": matrix})


def test_small_grids_by_path_enumeration():
    """Brute-force check: 90 seeded random grids from 1 x 1 to 3 x 3 with values 0-5, compared against
    a plain recursive search from every cell."""
    rng = Random(329)
    for _ in range(90):
        rows, cols = rng.randint(1, 3), rng.randint(1, 3)
        matrix = [[rng.randrange(6) for _ in range(cols)] for _ in range(rows)]

        def paths(r, c):
            best = 1
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if (0 <= nr < rows and 0 <= nc < cols
                        and matrix[nr][nc] > matrix[r][c]):
                    best = max(best, 1 + paths(nr, nc))
            return best

        expected = max(paths(r, c) for r in range(rows) for c in range(cols))
        check(lambda: Solution().longestIncreasingPath(matrix), expected, inputs={"matrix": matrix})


def test_maximum_snake_and_plateau():
    """Performance: a 200 x 200 snake of values 0 to 39,999 whose increasing path visits all 40,000 cells,
    then a 200 x 200 plateau of 8s (answer 1)."""
    snake = []
    for r in range(200):
        row = list(range(200 * r, 200 * (r + 1)))
        snake.append(row if r % 2 == 0 else row[::-1])
    plateau = [[8] * 200 for _ in range(200)]
    for matrix, expected in [(snake, 40000), (plateau, 1)]:
        check(lambda: Solution().longestIncreasingPath(matrix), expected, inputs={"matrix": matrix})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
