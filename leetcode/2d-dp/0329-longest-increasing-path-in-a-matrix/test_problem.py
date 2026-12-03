from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("matrix", "expected"), [
    ([[9, 9, 4], [6, 6, 8], [2, 1, 1]], 4),
    ([[3, 4, 5], [3, 2, 6], [2, 2, 1]], 4),
    ([[1]], 1),
    ([[0]], 1),
    ([[2**31 - 1]], 1),
    ([[7, 7], [7, 7]], 1),
    ([[1, 100], [100, 2]], 2),
    ([[1, 5, 2, 3]], 2),
    ([[4], [3], [2], [1]], 4),
    ([[0, 2**31 - 1]], 2),
])
def test_examples_and_boundaries(matrix, expected):
    assert Solution().longestIncreasingPath(matrix) == expected


def test_small_grids_by_path_enumeration():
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
        assert Solution().longestIncreasingPath(matrix) == expected


def test_maximum_snake_and_plateau():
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
