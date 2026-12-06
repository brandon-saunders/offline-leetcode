from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('nums', 'expected'), [
    param([-2,1,-3,4,-1,2,1,-5,4], 6, id="example-1"),
    param([1], 1, id="example-2"),
    param([5,4,-1,7,8], 23, id="example-3"),
    param([-10000], -10000, id="single-negative", marks=hint("The subarray must be non-empty, so a lone negative is the answer, not 0.")),
    param([-5,-1,-3], -1, id="all-negative", marks=hint("All negative: the answer is the largest single element, -1.")),
    param([0,0,0], 0, id="all-zero", marks=hint("Zeros sum to 0.")),
    param([4,-10,5], 5, id="restart-after-drop", marks=hint("4 - 10 = -6 is worse than starting fresh at 5, so the running sum must reset.")),
    param([10000] * 100000, 1000000000, id="max-positive-100000", marks=hint("The whole array sums to 10^9. An O(n^2) scan over all subarrays times out.")),
    param([-10000] * 100000, -10000, id="max-negative-100000", marks=hint("100,000 copies of -10,000: the best is one element. Starting the max at 0 returns 0.")),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus all-negative and all-zero arrays, a case
    where the running sum must restart, and two 100,000-element arrays.

    - Initialize the best answer to nums[0] (or -inf), not 0. Otherwise all-negative arrays return 0.
    - Kadane: current = max(num, current + num). Resetting only when current hits exactly 0 misses negative running sums.
    - Update best after each element, including the first.
    """
    assert Solution().maxSubArray(nums[:]) == expected


def test_exhaustive_subarrays():
    """Brute-force check: every array of length 1-6 built from -2, 0, and 3, compared against the max sum
    over every (i, j) subarray. The Message line shows the array that broke.

    - Arrays of only -2 need the answer -2. Check the initial value of best.
    - Reset the running sum when it goes negative, then still compare it against best.
    """
    for n in range(1, 7):
        for nums in product((-2, 0, 3), repeat=n):
            expected = max(sum(nums[i:j]) for i in range(n) for j in range(i + 1, n + 1))
            assert Solution().maxSubArray(list(nums)) == expected, nums


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
