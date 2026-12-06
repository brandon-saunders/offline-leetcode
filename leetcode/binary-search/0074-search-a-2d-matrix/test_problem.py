from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


EXAMPLE_MATRIX = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]


@pytest.mark.parametrize(
    ("matrix", "target", "expected"),
    [
        param(EXAMPLE_MATRIX, 3, True, id="example-1"),
        param(EXAMPLE_MATRIX, 13, False, id="example-2"),
        param([[-10_000]], -10_000, True, id="single-cell-found"),
        param([[10_000]], 9_999, False, id="single-cell-missing"),
        param([[-3, -3, 0, 6, 6]], -3, True, id="one-row-first"),
        param([[-3, -3, 0, 6, 6]], 6, True, id="one-row-last"),
        param([[-3, -3, 0, 6, 6]], 2, False, id="one-row-gap"),
        param([[-4], [0], [10_000]], 0, True, id="one-column-middle"),
        param([[-4], [0], [10_000]], -2, False, id="one-column-gap"),
        param([[-4], [0], [10_000]], 10_000, True, id="one-column-last"),
        param([[1, 1, 2], [5, 5, 5]], 2, True, id="last-of-row"),
        param([[1, 1, 2], [5, 5, 5]], 5, True, id="first-of-row"),
        param([[1, 1, 2], [5, 5, 5]], 3, False, id="between-rows"),
        param([[1, 1], [5, 5]], 0, False, id="below-all"),
        param([[1, 1], [5, 5]], 6, False, id="above-all"),
    ],
)
def test_examples_and_boundaries(matrix, target, expected):
    """Examples and edge cases: the two LeetCode examples plus 1 x 1, single-row, and single-column
    matrices, duplicates, and targets at row ends, between rows, and outside the range."""
    check(lambda: Solution().searchMatrix([row[:] for row in matrix], target), expected,
          inputs={"matrix": matrix, "target": target})


@pytest.mark.parametrize("seed", range(200))
def test_generated_matrix_against_membership(seed):
    """Brute-force check: 200 seeded matrices of 1-8 rows and 1-9 columns with non-decreasing values. Even
    seeds pick a target from the matrix, odd seeds pick any value near the range; the reference is a
    plain membership scan."""
    rng = Random(seed)
    rows, columns = rng.randint(1, 8), rng.randint(1, 9)
    value = rng.randint(-150, 20)
    matrix = []
    for _ in range(rows):
        row = [value]
        for _ in range(columns - 1):
            value += rng.randint(0, 4)
            row.append(value)
        matrix.append(row)
        value += rng.randint(1, 4)

    if seed % 2 == 0:
        target = rng.choice(rng.choice(matrix))
    else:
        target = rng.randint(matrix[0][0] - 3, matrix[-1][-1] + 3)
    expected = any(target in row for row in matrix)

    check(lambda: Solution().searchMatrix(matrix, target), expected, inputs={"matrix": matrix, "target": target})


@pytest.mark.parametrize(
    ("target", "expected"),
    [
        param(-10_000, False, id="below-min"),
        param(-9_999, True, id="first-cell"),
        param(0, False, id="even-absent"),
        param(9_999, True, id="last-cell"),
        param(10_000, False, id="above-max"),
    ],
)
def test_maximum_dimensions(target, expected):
    """Performance: a 100 x 100 matrix of the odd numbers from -9,999 to 9,999, searched for the first and
    last cells, an absent even value, and values just outside the range."""
    matrix = [list(range(start, start + 200, 2)) for start in range(-9_999, 10_001, 200)]
    check(lambda: Solution().searchMatrix(matrix, target), expected, inputs={"matrix": matrix, "target": target})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
