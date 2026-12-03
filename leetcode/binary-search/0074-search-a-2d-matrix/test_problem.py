from random import Random

import pytest

from problem import Solution


EXAMPLE_MATRIX = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]


@pytest.mark.parametrize(
    ("matrix", "target", "expected"),
    [
        (EXAMPLE_MATRIX, 3, True),
        (EXAMPLE_MATRIX, 13, False),
        ([[-10_000]], -10_000, True),
        ([[10_000]], 9_999, False),
        ([[-3, -3, 0, 6, 6]], -3, True),
        ([[-3, -3, 0, 6, 6]], 6, True),
        ([[-3, -3, 0, 6, 6]], 2, False),
        ([[-4], [0], [10_000]], 0, True),
        ([[-4], [0], [10_000]], -2, False),
        ([[-4], [0], [10_000]], 10_000, True),
        ([[1, 1, 2], [5, 5, 5]], 2, True),
        ([[1, 1, 2], [5, 5, 5]], 5, True),
        ([[1, 1, 2], [5, 5, 5]], 3, False),
        ([[1, 1], [5, 5]], 0, False),
        ([[1, 1], [5, 5]], 6, False),
    ],
)
def test_examples_and_boundaries(matrix, target, expected):
    assert Solution().searchMatrix([row[:] for row in matrix], target) is expected


@pytest.mark.parametrize("seed", range(200))
def test_generated_matrix_against_membership(seed):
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

    assert Solution().searchMatrix(matrix, target) is expected


@pytest.mark.parametrize(
    ("target", "expected"),
    [(-10_000, False), (-9_999, True), (0, False), (9_999, True), (10_000, False)],
)
def test_maximum_dimensions(target, expected):
    matrix = [list(range(start, start + 200, 2)) for start in range(-9_999, 10_001, 200)]
    assert Solution().searchMatrix(matrix, target) is expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
