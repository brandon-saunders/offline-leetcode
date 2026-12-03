from itertools import product
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("prices", "expected"), [
    ([1,2,3,0,2], 3), ([1], 0), ([0], 0), ([2,1], 0),
    ([0,1000], 1000), ([1,2,0,2], 2), ([1,2,0,2,0,2], 3),
    ([1,2,3,4], 3), ([4,3,2,1], 0), ([2,2,2,2], 0),
    ([0,1000] * 2500, 1250000), ([1000] * 5000, 0),
])
def test_examples_and_boundaries(prices, expected):
    assert Solution().maxProfit(prices[:]) == expected


def enumerate_schedules(prices, start=0):
    # Choose each next complete trade, then skip its cooldown day.
    best = 0
    for buy in range(start, len(prices)):
        for sell in range(buy + 1, len(prices)):
            profit = prices[sell] - prices[buy] + enumerate_schedules(prices, sell + 2)
            best = max(best, profit)
    return best


def test_short_prices_by_legal_trade_intervals():
    solver = Solution()
    for length in range(1, 7):
        for values in product(range(3), repeat=length):
            prices = list(values)
            assert solver.maxProfit(prices[:]) == enumerate_schedules(prices), prices
    rng = Random(309)
    for _ in range(70):
        prices = [rng.randrange(10) for _ in range(rng.randint(1, 9))]
        assert solver.maxProfit(prices[:]) == enumerate_schedules(prices)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
