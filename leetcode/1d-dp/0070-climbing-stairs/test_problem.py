from math import comb

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("n", "expected"), [
    param(2, 2, id="example-1"),
    param(3, 3, id="example-2"),
    param(1, 1, id="one-step", marks=hint("With one step there is exactly one way: a single 1-step move.")),
    param(4, 5, id="n-4", marks=hint("1+1+1+1, 1+1+2, 1+2+1, 2+1+1, 2+2: five ways.")),
    param(5, 8, id="n-5", marks=hint("The count follows Fibonacci: ways(5) = ways(4) + ways(3) = 5 + 3.")),
    param(45, 1836311903, id="max-n", marks=hint("n = 45 is the largest input. Plain recursion without memo is far too slow here.")),
])
def test_examples_and_boundaries(n, expected):
    """Examples and edge cases: the two LeetCode examples, n = 1, small n, and the maximum n = 45.

    - ways(n) = ways(n - 1) + ways(n - 2) with ways(0) = 1 and ways(1) = 1. Seeding ways(2) = 1 shifts every answer by one index.
    - n = 1 must return 1. A loop that assumes n >= 2 or indexes dp[2] on a size-2 array crashes here.
    - Recursion without memoization takes about 2^45 calls at n = 45. Use a loop or cache the results.
    """
    assert Solution().climbStairs(n) == expected


@pytest.mark.parametrize("n", range(1, 46))
def test_all_sizes_by_counting_two_step_positions(n):
    """Brute-force check: every n from 1 to 45, compared against a closed form that sums C(n - t, t)
    over the number t of 2-step moves.

    - If only small n fail, check the base cases and the first loop iteration.
    - If only large n fail, the code is probably too slow (no memo) or returns a value from the wrong index.
    - Return the count for exactly n steps, not n - 1 or n + 1. Compare with the neighbors in the failing range.
    """
    # With t two-step moves, there are n-t moves in total; choose their positions.
    expected = sum(comb(n - t, t) for t in range(n // 2 + 1))
    assert Solution().climbStairs(n) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
