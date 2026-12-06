from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("nums", "expected"), [
    param([1, 2, 3, 1], 4, id="example-1"),
    param([2, 7, 9, 3, 1], 12, id="example-2"),
    param([0], 0, id="single-zero"),
    param([400], 400, id="single-house"),
    param([2, 1], 2, id="two-houses"),
    param([2, 1, 1, 2], 4, id="skip-two"),
    param([1, 3, 1, 3, 100], 103, id="big-last-house"),
    param([0] * 100, 0, id="all-zero"),
    param([400] * 100, 20000, id="max-all-equal"),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus one and two houses, gaps of two, and
    100-house streets."""
    check(lambda: Solution().rob(nums), expected, inputs={"nums": nums})


def subset_optimum(nums):
    best = 0
    for mask in range(1 << len(nums)):
        if mask & (mask << 1):
            continue
        best = max(best, sum(value for i, value in enumerate(nums) if mask & (1 << i)))
    return best


def test_short_streets_against_subsets():
    """Brute-force check: every street of length 1-6 with values 0, 1, 4, compared against the best
    subset with no two adjacent houses."""
    solver = Solution()
    for size in range(1, 7):
        for values in product((0, 1, 4), repeat=size):
            nums = list(values)
            check(lambda: solver.rob(nums), subset_optimum(nums), inputs={"nums": nums})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
