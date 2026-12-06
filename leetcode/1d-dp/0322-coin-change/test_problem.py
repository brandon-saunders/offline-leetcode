from collections import deque
from itertools import combinations

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("coins", "amount", "expected"), [
    param([1, 2, 5], 11, 3, id="example-1"),
    param([2], 3, -1, id="example-2"),
    param([1], 0, 0, id="example-3"),
    param([1, 3, 4], 6, 2, id="greedy-trap", marks=hint("3 + 3 = 2 coins. Greedy 4 + 1 + 1 uses 3.")),
    param([2], 4, 2, id="single-coin-exact", marks=hint("4 = 2 + 2.")),
    param([5, 2, 1], 11, 3, id="unsorted-coins", marks=hint("Same as example 1 with coins in descending order; order must not matter.")),
    param([2, 4], 7, -1, id="odd-amount-even-coins", marks=hint("Even coins can never sum to 7, so return -1.")),
    param([2**31 - 1], 1, -1, id="huge-coin", marks=hint("The coin is larger than the amount; skip it rather than index dp[1 - coin].")),
    param([2**31 - 1], 0, 0, id="huge-coin-zero-amount", marks=hint("Amount 0 needs 0 coins whatever the coins are.")),
    param([186, 419, 83, 408], 6249, 20, id="mixed-large", marks=hint("No simple greedy works here; the full DP finds 20.")),
    param([1], 10000, 10000, id="max-amount-ones", marks=hint("10,000 coins of 1. A sentinel of 10,000 would tie the real answer; use amount + 1 or inf.")),
    param([2], 9999, -1, id="max-amount-impossible", marks=hint("An odd amount with only coin 2 is impossible.")),
    param([10000, 3], 10000, 1, id="one-big-coin", marks=hint("One coin of 10,000 beats any count of 3s.")),
    param(list(range(1, 13)), 24, 2, id="many-coins", marks=hint("12 + 12 = 24, two coins.")),
])
def test_examples_and_boundaries(coins, amount, expected):
    """Examples and edge cases: the three LeetCode examples plus greedy traps, impossible amounts, coins
    larger than the amount, and amount 10,000.

    - dp[0] = 0 and dp[t] = min(dp[t - coin] + 1) for coin <= t. Greedy largest-coin-first fails [1, 3, 4] with 6.
    - Return -1 when dp[amount] is still the sentinel. The sentinel must exceed any real answer: amount + 1 or float('inf').
    - Skip coins larger than t. A negative index like dp[t - coin] wraps around in Python and gives wrong counts.
    - Recursion without memo is exponential at amount 10,000. The table is O(amount * len(coins)).
    """
    assert Solution().coinChange(coins, amount) == expected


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
    against a breadth-first search over running totals. The Message line shows (coins, amount).

    - Amount 0 must return 0. A sentinel equal to amount (0 here) makes dp[0] look unreachable.
    - An unreachable amount must return -1, not the sentinel or float('inf').
    - If the count is too high, the min is skipping some coin; check the inner loop covers every coin.
    """
    solver = Solution()
    for size in range(1, 4):
        for coins in combinations(range(1, 7), size):
            for amount in range(25):
                assert solver.coinChange(list(coins), amount) == breadth_first_count(coins, amount), (coins, amount)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
