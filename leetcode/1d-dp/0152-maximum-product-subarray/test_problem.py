from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("nums", "expected"), [
    param([2, 3, -2, 4], 6, id="example-1"),
    param([-2, 0, -1], 0, id="example-2"),
    param([-2], -2, id="single-negative", marks=hint("The subarray must be nonempty, so one negative number is the answer.")),
    param([0], 0, id="single-zero", marks=hint("A lone 0 gives 0.")),
    param([-10], -10, id="single-large-negative", marks=hint("Starting best at 0 or 1 instead of nums[0] gives the wrong answer here.")),
    param([-10, -10], 100, id="two-negatives", marks=hint("Two negatives multiply to a positive: -10 * -10 = 100.")),
    param([-2, 3, -4], 24, id="negatives-at-ends", marks=hint("The whole array: the two negatives cancel.")),
    param([-2, -3, -4], 12, id="three-negatives", marks=hint("An odd count of negatives: drop one end, -3 * -4 = 12.")),
    param([0, 2], 2, id="zero-then-positive", marks=hint("A 0 resets the running product; the answer is the 2 after it.")),
    param([2, -5, -2, -4, 3], 24, id="min-becomes-max",
          marks=hint("[-2, -4, 3] = 24. The minimum product so far turns into the maximum after a negative.")),
    param([-1, -1], 1, id="two-minus-ones", marks=hint("-1 * -1 = 1 beats either -1 alone.")),
    param([10] * 9, 10**9, id="large-product", marks=hint("Nine 10s multiply to 10^9.")),
    param([0] * 20000, 0, id="max-length-zeros", marks=hint("20,000 zeros: every product is 0.")),
    param([-1] * 20000, 1, id="max-length-minus-ones", marks=hint("20,000 copies of -1: any even-length run gives 1. O(n^2) is too slow here.")),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus single elements, negative pairs, zeros,
    and 20,000-element arrays.

    - Track both the max and the min product ending at each index. A negative value swaps them, so compute both from the old values.
    - Start best, high, and low at nums[0], not 0 or 1. [-2] and [-10] must return the negative number.
    - A 0 must reset both products. max(value, value * high, value * low) does that on its own.
    - Checking every subarray is O(n^2), which is slow at n = 20,000. One pass with high and low is O(n).
    """
    assert Solution().maxProduct(nums) == expected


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
    of every subarray. The Message line shows the array.

    - Update high and low together from the previous values. Updating high first and then using the new high for low is a common bug.
    - Arrays with zeros between negatives test the reset; the best product may sit on one side of a 0.
    - A single -1 or -2 must be returned as is when it is the only choice.
    """
    solver = Solution()
    for size in range(1, 7):
        for values in product((-2, -1, 0, 2), repeat=size):
            nums = list(values)
            assert solver.maxProduct(nums) == brute_product(nums), nums


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
