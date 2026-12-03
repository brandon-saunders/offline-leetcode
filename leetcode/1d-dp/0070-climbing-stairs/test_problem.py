from math import comb

import pytest

from problem import Solution


@pytest.mark.parametrize(("n", "expected"), [(2, 2), (3, 3), (1, 1), (4, 5), (5, 8), (45, 1836311903)])
def test_examples_and_boundaries(n, expected):
    assert Solution().climbStairs(n) == expected


@pytest.mark.parametrize("n", range(1, 46))
def test_all_sizes_by_counting_two_step_positions(n):
    # With t two-step moves, there are n-t moves in total; choose their positions.
    expected = sum(comb(n - t, t) for t in range(n // 2 + 1))
    assert Solution().climbStairs(n) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
