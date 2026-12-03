from itertools import product
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("nums", "expected"), [
    ([3,1,5,8], 167), ([1,5], 10), ([0], 0), ([100], 100),
    ([0,0,0], 0), ([0,5], 5), ([2,0,3], 9),
    ([2,2], 6), ([1,1,1], 3), ([100,100], 10100),
    ([1] * 300, 300),
])
def test_examples_and_boundaries(nums, expected):
    assert Solution().maxCoins(nums[:]) == expected


def enumerate_burst_orders(values):
    # Work directly with the shrinking row, trying every first choice.
    if not values:
        return 0
    best = 0
    for i, value in enumerate(values):
        left = values[i - 1] if i else 1
        right = values[i + 1] if i + 1 < len(values) else 1
        score = left * value * right + enumerate_burst_orders(values[:i] + values[i + 1:])
        best = max(best, score)
    return best


def test_small_rows_by_all_orders():
    solver = Solution()
    for length in range(1, 5):
        for values in product(range(3), repeat=length):
            nums = list(values)
            assert solver.maxCoins(nums[:]) == enumerate_burst_orders(nums), nums
    rng = Random(312)
    for _ in range(50):
        nums = [rng.randrange(8) for _ in range(rng.randint(1, 6))]
        assert solver.maxCoins(nums[:]) == enumerate_burst_orders(nums), nums


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
