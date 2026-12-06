from collections import deque
from itertools import combinations

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("coins", "amount", "expected"), [
    param([1, 2, 5], 11, 3, id="example-1"),
    param([2], 3, -1, id="example-2"),
    param([1], 0, 0, id="example-3"),
    param([1, 3, 4], 6, 2, id="greedy-trap"),
    param([2], 4, 2, id="single-coin-exact"),
    param([5, 2, 1], 11, 3, id="unsorted-coins"),
    param([2, 4], 7, -1, id="odd-amount-even-coins"),
    param([2**31 - 1], 1, -1, id="huge-coin"),
    param([2**31 - 1], 0, 0, id="huge-coin-zero-amount"),
    param([186, 419, 83, 408], 6249, 20, id="mixed-large"),
    param([1], 10000, 10000, id="max-amount-ones"),
    param([2], 9999, -1, id="max-amount-impossible"),
    param([10000, 3], 10000, 1, id="one-big-coin"),
    param(list(range(1, 13)), 24, 2, id="many-coins"),
])
def test_examples_and_boundaries(coins, amount, expected):
    """Examples and edge cases: the three LeetCode examples plus greedy traps, impossible amounts, coins
    larger than the amount, and amount 10,000."""
    check(lambda: Solution().coinChange(coins, amount), expected, inputs={"coins": coins, "amount": amount})


def breadth_first_count(coins, amount):
    queue = deque([(0, 0)])
    seen = {0}
    while queue:
        total, count = queue.popleft()
        if total == amount:
            return count
        for coin in coins:
            following = total + coin
            if following <= amount and following not in seen:
                seen.add(following)
                queue.append((following, count + 1))
    return -1


def test_small_coin_sets_against_breadth_first_search():
    """Brute-force check: every set of 1-3 distinct coins from 1-6 and every amount 0-24, compared
    against a breadth-first search over running totals."""
    solver = Solution()
    for size in range(1, 4):
        for coins in combinations(range(1, 7), size):
            for amount in range(25):
                expected = breadth_first_count(coins, amount)
                check(lambda: solver.coinChange(list(coins), amount), expected,
                      inputs={"coins": list(coins), "amount": amount})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
