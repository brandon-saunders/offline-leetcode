from math import comb

import pytest

from problem import Solution


@pytest.mark.parametrize(("m", "n", "expected"), [
    (3, 7, 28), (3, 2, 3), (1, 1, 1), (1, 100, 1), (100, 1, 1),
    (2, 100, 100), (100, 2, 100), (17, 17, 601080390),
])
def test_examples_and_boundaries(m, n, expected):
    assert Solution().uniquePaths(m, n) == expected


def test_small_dimensions_by_move_positions():
    solver = Solution()
    for m in range(1, 11):
        for n in range(1, 11):
            # Choose which moves are downward among all required moves.
            assert solver.uniquePaths(m, n) == comb(m + n - 2, m - 1)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
