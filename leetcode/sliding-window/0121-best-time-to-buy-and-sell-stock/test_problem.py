from copy import deepcopy
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check

PARAMS = ('prices',)


def check_case(args, expected):
    check(lambda: Solution().maxProfit(*deepcopy(args)), expected, inputs=dict(zip(PARAMS, args)))


@pytest.mark.parametrize(("args", "expected"), [
    param(([7, 1, 5, 3, 6, 4],), 5, id="example-1"),
    param(([7, 6, 4, 3, 1],), 0, id="example-2"),
    param(([4],), 0, id="single-day"),
    param(([2, 2, 2],), 0, id="flat-prices"),
    param(([0, 10000],), 10000, id="zero-to-max"),
    param(([3, 8, 1, 7],), 6, id="later-low-wins"),
    param(([10, 1],), 0, id="falling-pair"),
    param(([1, 2, 1, 2],), 1, id="repeated-pattern"),
])
def test_examples_and_boundaries(args, expected):
    """Examples and edge cases: the two LeetCode examples plus one day, flat prices, the 0-to-10000 jump,
    a later low that wins, a falling pair, and a repeating up-down pattern."""
    check_case(args, expected)


def oracle(prices):
    return max([0] + [prices[j] - prices[i] for i in range(len(prices))
                      for j in range(i + 1, len(prices))])


@pytest.mark.parametrize("seed", range(160))
def test_generated_against_small_oracle(seed):
    """Brute-force check: 160 random price lists of length 1-20 with prices 0-20, compared against the best
    prices[j] - prices[i] over every pair i < j (or 0)."""
    rng = Random(seed)
    args = ([rng.randint(0, 20) for _ in range(rng.randint(1, 20))],)
    expected = oracle(*args)
    check_case(args, expected)


def test_large_structure():
    """Performance: 99,998 copies of 10000, then 0, then 10000; the answer is 10,000."""
    check_case(([10_000] * 99_998 + [0, 10_000],), 10_000)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
