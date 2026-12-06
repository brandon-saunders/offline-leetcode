from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("matrix", "expected"), [
    param([[9, 9, 4], [6, 6, 8], [2, 1, 1]], 4, id="example-1"),
    param([[3, 4, 5], [3, 2, 6], [2, 2, 1]], 4, id="example-2"),
    param([[1]], 1, id="example-3"),
    param([[0]], 1, id="single-zero", marks=hint("One cell is a path of length 1.")),
    param([[2**31 - 1]], 1, id="single-max-value", marks=hint("One cell with the largest value.")),
    param([[7, 7], [7, 7]], 1, id="all-equal", marks=hint("Steps must strictly increase, so equal neighbors do not connect.")),
    param([[1, 100], [100, 2]], 2, id="no-diagonals", marks=hint("1 and 2 sit on a diagonal, which is not a move. Each path is length 2.")),
    param([[1, 5, 2, 3]], 2, id="single-row", marks=hint("1 to 5, or 2 to 3. 5 to 2 goes down.")),
    param([[4], [3], [2], [1]], 4, id="single-column", marks=hint("Bottom to top: 1, 2, 3, 4.")),
    param([[0, 2**31 - 1]], 2, id="value-extremes", marks=hint("0 to 2^31 - 1. Do not use a sentinel like -1 or 2^31 that could clash with real values.")),
])
def test_examples_and_boundaries(matrix, expected):
    """Examples and edge cases: the three LeetCode examples plus single cells, equal values, no diagonal
    moves, a single row or column, and extreme values.

    - Move only up, down, left, right, and only to a strictly larger value. Allowing >= loops forever on equal cells.
    - The answer counts cells, not moves; a single cell gives 1.
    - Memoize the longest path starting at each cell. Without memo the search is exponential.
    """
    assert Solution().longestIncreasingPath(matrix) == expected


def test_small_grids_by_path_enumeration():
    """Brute-force check: 90 seeded random grids from 1 x 1 to 3 x 3 with values 0-5, compared against
    a plain recursive search from every cell. The Message line shows the matrix.

    - Check the bounds test for all four neighbors, including row 0 and the last column.
    - Start the search from every cell, not only from local minima or the top-left cell.
    - Equal neighbors are common here; they must not extend the path.
    """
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
        assert Solution().longestIncreasingPath(matrix) == expected, repr(matrix)


def test_maximum_snake_and_plateau():
    """Performance: a 200 x 200 snake of values 0 to 39,999 whose increasing path visits all 40,000 cells,
    then a 200 x 200 plateau of 8s (answer 1).

    - Memoize or use topological layers so each cell is solved once: O(m * n). Without memo the snake is far too slow.
    - Recursive DFS goes 40,000 levels deep here. conftest.py raises the recursion limit, but an iterative BFS by indegree avoids the risk.
    - The plateau must return 1: equal values are not increasing.
    """
    matrix = []
    for r in range(200):
        row = list(range(200 * r, 200 * (r + 1)))
        matrix.append(row if r % 2 == 0 else row[::-1])
    assert Solution().longestIncreasingPath(matrix) == 40000
    assert Solution().longestIncreasingPath([[8] * 200 for _ in range(200)]) == 1


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
