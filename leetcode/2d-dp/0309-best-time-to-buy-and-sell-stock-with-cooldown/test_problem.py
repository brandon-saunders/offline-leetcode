from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("prices", "expected"), [
    param([1,2,3,0,2], 3, id="example-1"),
    param([1], 0, id="example-2"),
    param([0], 0, id="single-zero"),
    param([2,1], 0, id="falling-pair"),
    param([0,1000], 1000, id="one-trade"),
    param([1,2,0,2], 2, id="cooldown-blocks"),
    param([1,2,0,2,0,2], 3, id="cooldown-skip"),
    param([1,2,3,4], 3, id="rising"),
    param([4,3,2,1], 0, id="falling"),
    param([2,2,2,2], 0, id="flat"),
    param([0,1000] * 2500, 1250000, id="max-alternating"),
    param([1000] * 5000, 0, id="max-flat"),
])
def test_examples_and_boundaries(prices, expected):
    """Examples and edge cases: the two LeetCode examples plus one price, falling, rising, and flat
    prices, cooldown conflicts, and 5,000 prices."""
    check(lambda: Solution().maxProfit(prices[:]), expected, inputs={"prices": prices})


def enumerate_schedules(prices, start=0):
    # Choose each next complete trade, then skip its cooldown day.
    best = 0
    for buy in range(start, len(prices)):
        for sell in range(buy + 1, len(prices)):
            profit = prices[sell] - prices[buy] + enumerate_schedules(prices, sell + 2)
            best = max(best, profit)
    return best


def test_short_prices_by_legal_trade_intervals():
    """Brute-force check: every price list of length 1-6 over 0-2, then 70 seeded random lists of length
    1-9 with prices 0-9, compared against trying every schedule of trades with a cooldown day after
    each sale."""
    solver = Solution()
    for length in range(1, 7):
        for values in product(range(3), repeat=length):
            prices = list(values)
            check(lambda: solver.maxProfit(prices[:]), enumerate_schedules(prices), inputs={"prices": prices})
    rng = Random(309)
    for _ in range(70):
        prices = [rng.randrange(10) for _ in range(rng.randint(1, 9))]
        check(lambda: solver.maxProfit(prices[:]), enumerate_schedules(prices), inputs={"prices": prices})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
