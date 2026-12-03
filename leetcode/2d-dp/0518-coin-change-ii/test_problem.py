from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("amount", "coins", "expected"), [
    (5, [1, 2, 5], 4),
    (3, [2], 0),
    (10, [10], 1),
    (0, [1], 1),
    (0, [2, 5, 7], 1),
    (4, [1, 2], 3),
    (6, [2], 1),
    (1, [2, 3], 0),
    (5, [5, 2, 1], 4),
    (5000, [1, 5000], 2),
    (5000, list(range(4701, 5001)), 1),
])
def test_examples_and_boundaries(amount, coins, expected):
    assert Solution().change(amount, coins) == expected


def test_quantity_enumeration():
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
