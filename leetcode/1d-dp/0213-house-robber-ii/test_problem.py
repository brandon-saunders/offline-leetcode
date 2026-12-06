from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("nums", "expected"), [
    param([2, 3, 2], 3, id="example-1"),
    param([1, 2, 3, 1], 4, id="example-2"),
    param([1, 2, 3], 3, id="example-3"),
    param([0], 0, id="single-zero"),
    param([1000], 1000, id="single-house"),
    param([4, 7], 7, id="two-houses"),
    param([7, 4], 7, id="two-houses-reversed"),
    param([5, 1, 1, 5], 6, id="ends-are-neighbors"),
    param([1, 8, 1, 8, 1], 16, id="skip-both-ends"),
    param([1000] * 100, 50000, id="max-even-circle"),
    param([1000] * 99, 49000, id="max-odd-circle"),
    param([0] * 100, 0, id="all-zero"),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus one and two houses, the first and last
    houses as neighbors, and 99- and 100-house circles."""
    check(lambda: Solution().rob(nums), expected, inputs={"nums": nums})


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
    subset with no two neighbors, counting the first and last houses as neighbors."""
    solver = Solution()
    for size in range(1, 7):
        for values in product((0, 1, 4), repeat=size):
            nums = list(values)
            check(lambda: solver.rob(nums), circle_optimum(nums), inputs={"nums": nums})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
