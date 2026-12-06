from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("nums", "expected"), [
    param([2, 3, -2, 4], 6, id="example-1"),
    param([-2, 0, -1], 0, id="example-2"),
    param([-2], -2, id="single-negative"),
    param([0], 0, id="single-zero"),
    param([-10], -10, id="single-large-negative"),
    param([-10, -10], 100, id="two-negatives"),
    param([-2, 3, -4], 24, id="negatives-at-ends"),
    param([-2, -3, -4], 12, id="three-negatives"),
    param([0, 2], 2, id="zero-then-positive"),
    param([2, -5, -2, -4, 3], 24, id="min-becomes-max"),
    param([-1, -1], 1, id="two-minus-ones"),
    param([10] * 9, 10**9, id="large-product"),
    param([0] * 20000, 0, id="max-length-zeros"),
    param([-1] * 20000, 1, id="max-length-minus-ones"),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus single elements, negative pairs, zeros,
    and 20,000-element arrays."""
    check(lambda: Solution().maxProduct(nums), expected, inputs={"nums": nums})


def brute_product(nums):
    best = nums[0]
    for start in range(len(nums)):
        value = 1
        for end in range(start, len(nums)):
            value *= nums[end]
            best = max(best, value)
    return best


def test_all_short_sign_patterns():
    """Brute-force check: every array of length 1-6 over -2, -1, 0, 2, compared against the best product
    of every subarray."""
    solver = Solution()
    for size in range(1, 7):
        for values in product((-2, -1, 0, 2), repeat=size):
            nums = list(values)
            check(lambda: solver.maxProduct(nums), brute_product(nums), inputs={"nums": nums})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
