from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(('nums', 'expected'), [
    param([-2,1,-3,4,-1,2,1,-5,4], 6, id="example-1"),
    param([1], 1, id="example-2"),
    param([5,4,-1,7,8], 23, id="example-3"),
    param([-10000], -10000, id="single-negative"),
    param([-5,-1,-3], -1, id="all-negative"),
    param([0,0,0], 0, id="all-zero"),
    param([4,-10,5], 5, id="restart-after-drop"),
    param([10000] * 100000, 1000000000, id="max-positive-100000"),
    param([-10000] * 100000, -10000, id="max-negative-100000"),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus all-negative and all-zero arrays, a case
    where the running sum must restart, and two 100,000-element arrays."""
    check(lambda: Solution().maxSubArray(nums[:]), expected, inputs={"nums": nums})


def test_exhaustive_subarrays():
    """Brute-force check: every array of length 1-6 built from -2, 0, and 3, compared against the max sum
    over every (i, j) subarray."""
    for n in range(1, 7):
        for nums in product((-2, 0, 3), repeat=n):
            expected = max(sum(nums[i:j]) for i in range(n) for j in range(i + 1, n + 1))
            check(lambda: Solution().maxSubArray(list(nums)), expected, inputs={"nums": list(nums)})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
