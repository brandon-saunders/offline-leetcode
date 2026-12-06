from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("nums", "expected"), [
    param([3,1,5,8], 167, id="example-1"),
    param([1,5], 10, id="example-2"),
    param([0], 0, id="single-zero", marks=hint("One balloon worth 0: 1 * 0 * 1.")),
    param([100], 100, id="single-balloon", marks=hint("One balloon between the padded 1s: 1 * 100 * 1.")),
    param([0,0,0], 0, id="all-zero", marks=hint("Every product has a 0.")),
    param([0,5], 5, id="zero-and-five", marks=hint("Burst 0 first (0), then 5 alone (5).")),
    param([2,0,3], 9, id="zero-in-middle", marks=hint("Burst 0 first, then 2 (1 * 2 * 3 = 6), then 3 (3).")),
    param([2,2], 6, id="two-equal", marks=hint("1 * 2 * 2 = 4, then 2 alone = 2.")),
    param([1,1,1], 3, id="all-ones", marks=hint("Each burst gives 1.")),
    param([100,100], 10100, id="two-large", marks=hint("1 * 100 * 100, then 100 alone.")),
    param([1] * 300, 300, id="max-length", marks=hint("300 balloons. O(n^3) interval DP is about 4.5 million steps; trying burst orders is factorial.")),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus single balloons, zeros, equal pairs, and
    300 balloons.

    - Pad nums with 1 at both ends. Then choose the balloon burst LAST in each open interval (left, right).
    - The coins for that last balloon k are vals[left] * vals[k] * vals[right], using the interval ends, not k's original neighbors.
    - Fill intervals by increasing width so dp[left][k] and dp[k][right] are ready. Return dp[0][n + 1].
    - Choosing the first balloon to burst does not split into independent halves; that approach is wrong or exponential.
    """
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
    """Brute-force check: every row of length 1-4 over 0-2, then 50 seeded random rows of length 1-6 with
    values 0-7, compared against trying every burst order. The Message line shows nums.

    - Check the open-interval bounds: k runs over left + 1 .. right - 1, not left .. right.
    - Rows with zeros show whether the padded 1s are used at both ends.
    """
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
