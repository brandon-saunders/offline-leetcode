from copy import deepcopy
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check

PARAMS = ('nums', 'k')


def check_case(args, expected):
    check(lambda: Solution().maxSlidingWindow(*deepcopy(args)), expected, inputs=dict(zip(PARAMS, args)))


@pytest.mark.parametrize(("args", "expected"), [
    param(([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7], id="example-1"),
    param(([1], 1), [1], id="example-2"),
    param(([5, 5, 1], 2), [5, 5], id="equal-values"),
    param(([9, 8, 7, 6], 2), [9, 8, 7], id="strictly-falling"),
    param(([-4, -2, -5], 2), [-2, -2], id="all-negative"),
    param(([3, 1, 2], 1), [3, 1, 2], id="k-equals-one"),
    param(([3, 1, 2], 3), [3], id="k-equals-n"),
])
def test_examples_and_boundaries(args, expected):
    """Examples and edge cases: the two LeetCode examples plus equal values, a falling array, all negative
    values, k = 1, and k = len(nums). The output has len(nums) - k + 1 values."""
    check_case(args, expected)


def oracle(nums, k):
    return [max(nums[i:i + k]) for i in range(len(nums) - k + 1)]


@pytest.mark.parametrize("seed", range(160))
def test_generated_against_small_oracle(seed):
    """Brute-force check: 160 random arrays of 1-30 values from -10 to 10 with a random k from 1 to len(nums),
    compared against max(nums[i:i + k]) for each window."""
    rng = Random(seed)
    nums = [rng.randint(-10, 10) for _ in range(rng.randint(1, 30))]
    args = (nums, rng.randint(1, len(nums)))
    expected = oracle(*args)
    check_case(args, expected)


def test_large_structure():
    """Performance: 100,000 values (10000 down to 1, repeated 10 times) with k = 50,000;
    every window max is 10,000."""
    nums = list(range(10_000, 0, -1)) * 10
    check_case((nums, 50_000), [10_000] * 50_001)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
