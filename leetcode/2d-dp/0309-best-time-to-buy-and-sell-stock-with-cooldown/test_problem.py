from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("prices", "expected"), [
    param([1,2,3,0,2], 3, id="example-1"),
    param([1], 0, id="example-2"),
    param([0], 0, id="single-zero", marks=hint("One price: no trade.")),
    param([2,1], 0, id="falling-pair", marks=hint("The price falls, so do not trade. The answer is never negative.")),
    param([0,1000], 1000, id="one-trade", marks=hint("Buy at 0, sell at 1,000.")),
    param([1,2,0,2], 2, id="cooldown-blocks", marks=hint("Selling on day 1 blocks the buy at 0 on day 2. The single trade 0 to 2 (profit 2) wins.")),
    param([1,2,0,2,0,2], 3, id="cooldown-skip", marks=hint("Trade 1 to 2, cool down on day 2, skip day 3, then trade 0 to 2 on days 4 and 5.")),
    param([1,2,3,4], 3, id="rising", marks=hint("One long trade 1 to 4. Splitting it would need cooldown days.")),
    param([4,3,2,1], 0, id="falling", marks=hint("Prices only fall: no trade.")),
    param([2,2,2,2], 0, id="flat", marks=hint("No price change, no profit.")),
    param([0,1000] * 2500, 1250000, id="max-alternating",
          marks=hint("The cooldown lands on the next 0, so one trade every 4 days: 1,250 trades. O(n) passes.")),
    param([1000] * 5000, 0, id="max-flat", marks=hint("5,000 equal prices.")),
])
def test_examples_and_boundaries(prices, expected):
    """Examples and edge cases: the two LeetCode examples plus one price, falling, rising, and flat
    prices, cooldown conflicts, and 5,000 prices.

    - Use three states: hold, sold (sold today), ready (free to buy). Buying reads ready, not sold, so the day after a sale is skipped.
    - Update all three from yesterday's values. Updating hold first and then using the new hold in sold lets you buy and sell the same day.
    - Start hold and sold at negative infinity and ready at 0. Return max(ready, sold).
    """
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
    """Brute-force check: every price list of length 1-6 over 0-2, then 70 seeded random lists of length
    1-9 with prices 0-9, compared against trying every schedule of trades with a cooldown day after
    each sale. The Message line shows prices.

    - Too high means a buy happened on the day right after a sale.
    - Too low means the cooldown is too long (two days), or ready does not carry over from sold.
    """
    solver = Solution()
    for length in range(1, 7):
        for values in product(range(3), repeat=length):
            prices = list(values)
            assert solver.maxProfit(prices[:]) == enumerate_schedules(prices), prices
    rng = Random(309)
    for _ in range(70):
        prices = [rng.randrange(10) for _ in range(rng.randint(1, 9))]
        assert solver.maxProfit(prices[:]) == enumerate_schedules(prices), prices


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
