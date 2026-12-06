from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("nums", "expected"), [
    param([1,5,11,5], True, id="example-1"),
    param([1,2,3,5], False, id="example-2"),
    param([1], False, id="single-small", marks=hint("One element cannot be split into two nonempty equal halves.")),
    param([100], False, id="single-large", marks=hint("One element: no partition.")),
    param([1,1], True, id="two-equal", marks=hint("[1] and [1].")),
    param([1,2,5], False, id="even-sum-no-split", marks=hint("The sum 8 is even, but no subset sums to 4.")),
    param([2,2,3,5], False, id="reuse-trap",
          marks=hint("No subset sums to 6. Reusing the 3 twice would fake one; loop s downward so each number is used once.")),
    param([3,3,3,3], True, id="all-equal-even-count", marks=hint("Two 3s on each side.")),
    param([1,99,100], True, id="big-element-alone", marks=hint("[100] and [1, 99].")),
    param([100] * 200, True, id="max-even-count", marks=hint("200 equal values split 100 and 100; target is 10,000.")),
    param([100] * 199, False, id="max-odd-count", marks=hint("199 copies of 100 sum to an even 19,900, but no subset reaches 9,950.")),
    param([1] * 200, True, id="max-ones", marks=hint("200 ones split 100 and 100.")),
])
def test_examples_and_single_use(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus single elements, even sums with no split,
    reuse traps, and 200-element arrays.

    - Return False right away for an odd sum. Then look for a subset summing to sum // 2.
    - In the 1D table, loop s from target down to num. Going up reuses the same number and fails [2, 2, 3, 5].
    - Return the bool True or False; the test uses `is`. Recursion without memo is exponential on 200 elements.
    """
    assert Solution().canPartition(nums[:]) is expected


@pytest.mark.parametrize("seed", range(120))
def test_subsets_oracle(seed):
    """Brute-force check: one seeded random array of 1-10 values from 1-20, compared against trying every
    subset for one that sums to half the total. The Message line shows nums.

    - A True where False is expected usually means a number was reused; check the inner loop runs downward.
    - A False where True is expected can mean dp[0] was not set to True, or the target was sum / 2 as a float.
    """
    rng = Random(seed)
    nums = [rng.randint(1, 20) for _ in range(rng.randint(1, 10))]
    total = sum(nums)
    expected = any(
        2 * sum(x for i, x in enumerate(nums) if mask >> i & 1) == total
        for mask in range(1 << len(nums))
    )
    assert Solution().canPartition(nums) is expected, repr(nums)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
