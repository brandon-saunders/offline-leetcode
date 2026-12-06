from copy import deepcopy
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("args", "expected"), [
    param(([7, 1, 5, 3, 6, 4],), 5, id="example-1"),
    param(([7, 6, 4, 3, 1],), 0, id="example-2"),
    param(([4],), 0, id="single-day", marks=hint("One day allows no buy and sell pair, so the profit is 0.")),
    param(([2, 2, 2],), 0, id="flat-prices", marks=hint("Equal prices give 0 profit; the answer is never negative.")),
    param(([0, 10000],), 10000, id="zero-to-max", marks=hint("Buy at 0 and sell at 10000 for the largest possible profit.")),
    param(([3, 8, 1, 7],), 6, id="later-low-wins", marks=hint("First 8 - 3 = 5, then a new low of 1 and 7 - 1 = 6. min_price must keep updating after the first good pair.")),
    param(([10, 1],), 0, id="falling-pair", marks=hint("Selling must come after buying, so a price drop gives 0, not 9.")),
    param(([1, 2, 1, 2],), 1, id="repeated-pattern", marks=hint("Profit 1 is reached twice; do not add separate transactions together.")),
])
def test_examples_and_boundaries(args, expected):
    """Examples and edge cases: the two LeetCode examples plus one day, flat prices, the 0-to-10000 jump,
    a later low that wins, a falling pair, and a repeating up-down pattern.

    - Track the lowest price seen so far and, for each day, the profit price - min_price. Start best at 0 so falling prices return 0.
    - Sell must come after buy: max(prices) - min(prices) is wrong when the max comes first.
    - Only one transaction is allowed; summing every rise gives 2 on [1, 2, 1, 2] instead of 1.
    """
    result = Solution().maxProfit(*deepcopy(args))
    assert result == expected


def oracle(prices):
    return max([0] + [prices[j] - prices[i] for i in range(len(prices))
                      for j in range(i + 1, len(prices))])


@pytest.mark.parametrize("seed", range(160))
def test_generated_against_small_oracle(seed):
    """Brute-force check: 160 random price lists of length 1-20 with prices 0-20, compared against the best
    prices[j] - prices[i] over every pair i < j (or 0). The Message line shows the prices.

    - Compare each price only with the minimum of the days before it. Using the overall minimum lets a later low pair with an earlier high.
    - Return 0, not a negative number, when prices only fall.
    """
    rng = Random(seed)
    args = ([rng.randint(0, 20) for _ in range(rng.randint(1, 20))],)
    expected = oracle(*args)
    result = Solution().maxProfit(*deepcopy(args))
    assert result == expected, repr(args)


def test_large_structure():
    """Performance: 99,998 copies of 10000, then 0, then 10000; the answer is 10,000.

    - Checking every buy/sell pair is O(n^2), about 5 billion steps here. One pass with a running minimum is O(n).
    - The best buy is the second-to-last day; make sure min_price keeps updating until the end.
    """
    assert Solution().maxProfit([10_000] * 99_998 + [0, 10_000]) == 10_000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
