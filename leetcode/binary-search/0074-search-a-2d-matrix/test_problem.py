from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


EXAMPLE_MATRIX = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]


@pytest.mark.parametrize(
    ("matrix", "target", "expected"),
    [
        param(EXAMPLE_MATRIX, 3, True, id="example-1"),
        param(EXAMPLE_MATRIX, 13, False, id="example-2"),
        param([[-10_000]], -10_000, True, id="single-cell-found", marks=hint("A 1 x 1 matrix holding the target.")),
        param([[10_000]], 9_999, False, id="single-cell-missing", marks=hint("A 1 x 1 matrix without the target.")),
        param([[-3, -3, 0, 6, 6]], -3, True, id="one-row-first",
              marks=hint("One row with duplicates; the target is the first value.")),
        param([[-3, -3, 0, 6, 6]], 6, True, id="one-row-last",
              marks=hint("The target is the last value in the only row. The search range must include index m * n - 1.")),
        param([[-3, -3, 0, 6, 6]], 2, False, id="one-row-gap", marks=hint("2 falls between 0 and 6, so it is absent.")),
        param([[-4], [0], [10_000]], 0, True, id="one-column-middle",
              marks=hint("One column: index k maps to row k // 1 and column k % 1. Divide by the column count, not the row count.")),
        param([[-4], [0], [10_000]], -2, False, id="one-column-gap", marks=hint("-2 falls between rows, so it is absent.")),
        param([[-4], [0], [10_000]], 10_000, True, id="one-column-last", marks=hint("The target is in the last row.")),
        param([[1, 1, 2], [5, 5, 5]], 2, True, id="last-of-row",
              marks=hint("The target ends the first row. A row search that picks the row by first value must still check the end of the row.")),
        param([[1, 1, 2], [5, 5, 5]], 5, True, id="first-of-row", marks=hint("The target starts the second row.")),
        param([[1, 1, 2], [5, 5, 5]], 3, False, id="between-rows", marks=hint("3 is above the first row's last value and below the second row's first.")),
        param([[1, 1], [5, 5]], 0, False, id="below-all", marks=hint("The target is below every value; the row search must not pick row -1.")),
        param([[1, 1], [5, 5]], 6, False, id="above-all", marks=hint("The target is above every value; the search must not read past the last row.")),
    ],
)
def test_examples_and_boundaries(matrix, target, expected):
    """Examples and edge cases: the two LeetCode examples plus 1 x 1, single-row, and single-column
    matrices, duplicates, and targets at row ends, between rows, and outside the range.

    - Treat the matrix as one sorted list of m * n values: index k is matrix[k // n][k % n] with n = number of columns.
    - Search lo = 0 to hi = m * n - 1 with while lo <= hi. Starting hi at m * n reads past the last cell.
    - Return a real bool; the test uses `is`.
    """
    assert Solution().searchMatrix([row[:] for row in matrix], target) is expected


@pytest.mark.parametrize("seed", range(200))
def test_generated_matrix_against_membership(seed):
    """Brute-force check: 200 seeded matrices of 1-8 rows and 1-9 columns with non-decreasing values. Even
    seeds pick a target from the matrix, odd seeds pick any value near the range; the reference is a
    plain membership scan.

    - The Message line shows (matrix, target). Run them in the -d debug block.
    - Rows and columns often differ. Check that k // n and k % n use the column count.
    - Targets just outside the range must return False without an index error.
    """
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

    original = [row[:] for row in matrix]
    assert Solution().searchMatrix(matrix, target) is expected, repr((original, target))


@pytest.mark.parametrize(
    ("target", "expected"),
    [
        param(-10_000, False, id="below-min", marks=hint("-10,000 is below the first value -9,999.")),
        param(-9_999, True, id="first-cell", marks=hint("-9,999 is matrix[0][0].")),
        param(0, False, id="even-absent", marks=hint("The matrix holds only odd numbers, so 0 is absent.")),
        param(9_999, True, id="last-cell", marks=hint("9,999 is the last cell, matrix[99][99].")),
        param(10_000, False, id="above-max", marks=hint("10,000 is above the last value.")),
    ],
)
def test_maximum_dimensions(target, expected):
    """Performance: a 100 x 100 matrix of the odd numbers from -9,999 to 9,999, searched for the first and
    last cells, an absent even value, and values just outside the range.

    - Scanning every cell is O(m * n). One binary search over the flattened index is O(log(m * n)).
    - The first and last cells test both ends of the search range.
    """
    matrix = [list(range(start, start + 200, 2)) for start in range(-9_999, 10_001, 200)]
    assert Solution().searchMatrix(matrix, target) is expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
