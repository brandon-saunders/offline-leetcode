from collections import deque
from itertools import combinations

import pytest

from problem import Solution


@pytest.mark.parametrize(("coins", "amount", "expected"), [
    ([1, 2, 5], 11, 3), ([2], 3, -1), ([1], 0, 0),
    ([1, 3, 4], 6, 2), ([2], 4, 2), ([5, 2, 1], 11, 3),
    ([2, 4], 7, -1), ([2**31 - 1], 1, -1), ([2**31 - 1], 0, 0),
    ([186, 419, 83, 408], 6249, 20), ([1], 10000, 10000),
    ([2], 9999, -1), ([10000, 3], 10000, 1),
    (list(range(1, 13)), 24, 2),
])
def test_examples_and_boundaries(coins, amount, expected):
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
    solver = Solution()
    for size in range(1, 4):
        for coins in combinations(range(1, 7), size):
            for amount in range(25):
                assert solver.coinChange(list(coins), amount) == breadth_first_count(coins, amount), (coins, amount)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
