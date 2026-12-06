from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("amount", "coins", "expected"), [
    param(5, [1, 2, 5], 4, id="example-1"),
    param(3, [2], 0, id="example-2"),
    param(10, [10], 1, id="example-3"),
    param(0, [1], 1, id="zero-amount", marks=hint("Amount 0 has one combination: use no coins. ways[0] = 1.")),
    param(0, [2, 5, 7], 1, id="zero-amount-no-one", marks=hint("Amount 0 is 1 even when no coin is 1.")),
    param(4, [1, 2], 3, id="order-ignored", marks=hint("1+1+1+1, 1+1+2, 2+2. 1+2+1 and 2+1+1 are the same combination.")),
    param(6, [2], 1, id="single-coin-repeat", marks=hint("Three 2s; coins may be reused.")),
    param(1, [2, 3], 0, id="too-small", marks=hint("Every coin is larger than the amount.")),
    param(5, [5, 2, 1], 4, id="unsorted-coins", marks=hint("Example 1 with coins in reverse order; the count must not change.")),
    param(5000, [1, 5000], 2, id="max-amount-two-ways", marks=hint("5,000 ones or one 5,000 coin.")),
    param(5000, list(range(4701, 5001)), 1, id="many-big-coins", marks=hint("Only the 5,000 coin works; any two coins exceed 5,000.")),
])
def test_examples_and_boundaries(amount, coins, expected):
    """Examples and edge cases: the three LeetCode examples plus amount 0, order-insensitive counts,
    unsorted coins, and amount 5,000.

    - Loop coins on the outside and totals on the inside. Totals outside counts orderings (gives 5 for amount 4 with [1, 2]).
    - Loop totals upward from coin so each coin can be reused. Looping downward allows each coin only once.
    - ways[0] = 1. Recursion without memo is exponential at amount 5,000; the table is O(len(coins) * amount).
    """
    assert Solution().change(amount, coins) == expected


def test_quantity_enumeration():
    """Brute-force check: 120 seeded random sets of 1-5 distinct coins from 1-9 and amounts 0-22,
    compared against trying every count of each coin. The Message line shows (amount, coins).

    - Too high means orderings are counted; put the coin loop outside.
    - Too low means a coin is used at most once; loop totals upward.
    """
    rng = Random(518)
    for _ in range(120):
        coins = rng.sample(range(1, 10), rng.randint(1, 5))
        amount = rng.randrange(23)

        def count(index, remaining):
            if index == len(coins):
                return int(remaining == 0)
            return sum(count(index + 1, remaining - used)
                       for used in range(0, remaining + 1, coins[index]))

        expected = count(0, amount)
        assert Solution().change(amount, coins) == expected, (amount, coins)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
