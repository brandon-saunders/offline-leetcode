from math import comb

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("n", "expected"), [
    param(2, 2, id="example-1"),
    param(3, 3, id="example-2"),
    param(1, 1, id="one-step"),
    param(4, 5, id="n-4"),
    param(5, 8, id="n-5"),
    param(45, 1836311903, id="max-n"),
])
def test_examples_and_boundaries(n, expected):
    """Examples and edge cases: the two LeetCode examples, n = 1, small n, and the maximum n = 45."""
    check(lambda: Solution().climbStairs(n), expected, inputs={"n": n})


@pytest.mark.parametrize("n", range(1, 46))
def test_all_sizes_by_counting_two_step_positions(n):
    """Brute-force check: every n from 1 to 45, compared against a closed form that sums C(n - t, t)
    over the number t of 2-step moves."""
    # With t two-step moves, there are n-t moves in total; choose their positions.
    expected = sum(comb(n - t, t) for t in range(n // 2 + 1))
    check(lambda: Solution().climbStairs(n), expected, inputs={"n": n})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
