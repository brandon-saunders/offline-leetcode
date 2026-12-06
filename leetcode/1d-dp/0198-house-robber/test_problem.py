from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("nums", "expected"), [
    param([1, 2, 3, 1], 4, id="example-1"),
    param([2, 7, 9, 3, 1], 12, id="example-2"),
    param([0], 0, id="single-zero", marks=hint("One house worth 0.")),
    param([400], 400, id="single-house", marks=hint("One house: rob it.")),
    param([2, 1], 2, id="two-houses", marks=hint("Two adjacent houses: take the larger one.")),
    param([2, 1, 1, 2], 4, id="skip-two", marks=hint("Rob the first and last houses, skipping two in a row. Alternating odd/even picks get 3.")),
    param([1, 3, 1, 3, 100], 103, id="big-last-house", marks=hint("3 + 100 = 103: the choice at the end changes which earlier houses to take.")),
    param([0] * 100, 0, id="all-zero", marks=hint("100 houses worth 0.")),
    param([400] * 100, 20000, id="max-all-equal", marks=hint("100 equal houses: every other one, 50 * 400.")),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus one and two houses, gaps of two, and
    100-house streets.

    - dp[i] = max(dp[i - 1], dp[i - 2] + nums[i]). Summing even or odd indices fails [2, 1, 1, 2].
    - One or two houses must work. Code that reads nums[1] or dp[i - 2] without a guard crashes on [400].
    - Return the best total over the whole street, not dp at the second-to-last house.
    """
    assert Solution().rob(nums) == expected


def subset_optimum(nums):
    best = 0
    for mask in range(1 << len(nums)):
        if mask & (mask << 1):
            continue
        best = max(best, sum(value for i, value in enumerate(nums) if mask & (1 << i)))
    return best


def test_short_streets_against_subsets():
    """Brute-force check: every street of length 1-6 with values 0, 1, 4, compared against the best
    subset with no two adjacent houses. The Message line shows the street.

    - Check the recurrence by hand on the failing street; each step takes max(skip, rob).
    - Shift both rolling variables each step: (two_back, previous) = (previous, current).
    - Start both rolling values at 0 so the first house is compared against an empty street, not against itself.
    """
    solver = Solution()
    for size in range(1, 7):
        for values in product((0, 1, 4), repeat=size):
            nums = list(values)
            assert solver.rob(nums) == subset_optimum(nums), nums


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
