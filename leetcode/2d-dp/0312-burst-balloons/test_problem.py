from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("nums", "expected"), [
    param([3,1,5,8], 167, id="example-1"),
    param([1,5], 10, id="example-2"),
    param([0], 0, id="single-zero"),
    param([100], 100, id="single-balloon"),
    param([0,0,0], 0, id="all-zero"),
    param([0,5], 5, id="zero-and-five"),
    param([2,0,3], 9, id="zero-in-middle"),
    param([2,2], 6, id="two-equal"),
    param([1,1,1], 3, id="all-ones"),
    param([100,100], 10100, id="two-large"),
    param([1] * 300, 300, id="max-length"),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus single balloons, zeros, equal pairs, and
    300 balloons."""
    check(lambda: Solution().maxCoins(nums[:]), expected, inputs={"nums": nums})


def enumerate_burst_orders(values):
    # Work directly with the shrinking row, trying every first choice.
    if not values:
        return 0
    best = 0
    for i, value in enumerate(values):
        left = values[i - 1] if i else 1
        right = values[i + 1] if i + 1 < len(values) else 1
        score = left * value * right + enumerate_burst_orders(values[:i] + values[i + 1:])
        best = max(best, score)
    return best


def test_small_rows_by_all_orders():
    """Brute-force check: every row of length 1-4 over 0-2, then 50 seeded random rows of length 1-6 with
    values 0-7, compared against trying every burst order."""
    solver = Solution()
    for length in range(1, 5):
        for values in product(range(3), repeat=length):
            nums = list(values)
            check(lambda: solver.maxCoins(nums[:]), enumerate_burst_orders(nums), inputs={"nums": nums})
    rng = Random(312)
    for _ in range(50):
        nums = [rng.randrange(8) for _ in range(rng.randint(1, 6))]
        check(lambda: solver.maxCoins(nums[:]), enumerate_burst_orders(nums), inputs={"nums": nums})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
