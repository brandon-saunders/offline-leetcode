from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("amount", "coins", "expected"), [
    param(5, [1, 2, 5], 4, id="example-1"),
    param(3, [2], 0, id="example-2"),
    param(10, [10], 1, id="example-3"),
    param(0, [1], 1, id="zero-amount"),
    param(0, [2, 5, 7], 1, id="zero-amount-no-one"),
    param(4, [1, 2], 3, id="order-ignored"),
    param(6, [2], 1, id="single-coin-repeat"),
    param(1, [2, 3], 0, id="too-small"),
    param(5, [5, 2, 1], 4, id="unsorted-coins"),
    param(5000, [1, 5000], 2, id="max-amount-two-ways"),
    param(5000, list(range(4701, 5001)), 1, id="many-big-coins"),
])
def test_examples_and_boundaries(amount, coins, expected):
    """Examples and edge cases: the three LeetCode examples plus amount 0, order-insensitive counts,
    unsorted coins, and amount 5,000."""
    check(lambda: Solution().change(amount, coins), expected, inputs={"amount": amount, "coins": coins})


def test_quantity_enumeration():
    """Brute-force check: 120 seeded random sets of 1-5 distinct coins from 1-9 and amounts 0-22,
    compared against trying every count of each coin."""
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
        check(lambda: Solution().change(amount, coins), expected, inputs={"amount": amount, "coins": coins})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
