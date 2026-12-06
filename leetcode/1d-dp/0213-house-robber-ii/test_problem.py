from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("nums", "expected"), [
    param([2, 3, 2], 3, id="example-1"),
    param([1, 2, 3, 1], 4, id="example-2"),
    param([1, 2, 3], 3, id="example-3"),
    param([0], 0, id="single-zero", marks=hint("One house worth 0.")),
    param([1000], 1000, id="single-house",
          marks=hint("With one house, nums[:-1] and nums[1:] are both empty. Return nums[0] directly.")),
    param([4, 7], 7, id="two-houses", marks=hint("Two houses are adjacent both ways: take the larger.")),
    param([7, 4], 7, id="two-houses-reversed", marks=hint("Same as [4, 7] with the larger house first.")),
    param([5, 1, 1, 5], 6, id="ends-are-neighbors", marks=hint("The two 5s touch in the circle, so 10 is not allowed; 5 + 1 = 6.")),
    param([1, 8, 1, 8, 1], 16, id="skip-both-ends", marks=hint("Take the two 8s; the 1s at both ends are left out.")),
    param([1000] * 100, 50000, id="max-even-circle", marks=hint("100 houses in a circle: every other one, 50 houses.")),
    param([1000] * 99, 49000, id="max-odd-circle",
          marks=hint("99 houses in a circle allow only 49, since houses 0 and 98 are neighbors.")),
    param([0] * 100, 0, id="all-zero", marks=hint("100 houses worth 0.")),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus one and two houses, the first and last
    houses as neighbors, and 99- and 100-house circles.

    - The first and last houses are neighbors. Run linear House Robber on nums[:-1] and nums[1:] and take the max.
    - One house needs its own case: both ranges are empty and would return 0 instead of nums[0].
    - Using nums[1:-1] (dropping both ends) misses answers that use one end, such as [1, 2, 3, 1] = 4.
    """
    assert Solution().rob(nums) == expected


def circle_optimum(nums):
    best = 0
    n = len(nums)
    for mask in range(1 << n):
        if mask & (mask << 1):
            continue
        if n > 1 and mask & 1 and mask & (1 << (n - 1)):
            continue
        best = max(best, sum(value for i, value in enumerate(nums) if mask & (1 << i)))
    return best


def test_small_circles_against_subsets():
    """Brute-force check: every circle of length 1-6 with values 0, 1, 4, compared against the best
    subset with no two neighbors, counting the first and last houses as neighbors. The Message line
    shows the circle.

    - If the answer is too high, the first and last houses were both robbed.
    - If it is too low, one of the two ranges was cut short, for example range(1, n - 1) instead of range(1, n).
    - Length 1 and 2 circles need the same care as the table cases.
    """
    solver = Solution()
    for size in range(1, 7):
        for values in product((0, 1, 4), repeat=size):
            nums = list(values)
            assert solver.rob(nums) == circle_optimum(nums), nums


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
