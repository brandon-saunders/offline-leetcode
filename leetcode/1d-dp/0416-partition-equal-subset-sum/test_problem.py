from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("nums", "expected"), [
    param([1,5,11,5], True, id="example-1"),
    param([1,2,3,5], False, id="example-2"),
    param([1], False, id="single-small"),
    param([100], False, id="single-large"),
    param([1,1], True, id="two-equal"),
    param([1,2,5], False, id="even-sum-no-split"),
    param([2,2,3,5], False, id="reuse-trap"),
    param([3,3,3,3], True, id="all-equal-even-count"),
    param([1,99,100], True, id="big-element-alone"),
    param([100] * 200, True, id="max-even-count"),
    param([100] * 199, False, id="max-odd-count"),
    param([1] * 200, True, id="max-ones"),
])
def test_examples_and_single_use(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus single elements, even sums with no split,
    reuse traps, and 200-element arrays."""
    check(lambda: Solution().canPartition(nums[:]), expected, inputs={"nums": nums})


@pytest.mark.parametrize("seed", range(120))
def test_subsets_oracle(seed):
    """Brute-force check: one seeded random array of 1-10 values from 1-20, compared against trying every
    subset for one that sums to half the total."""
    rng = Random(seed)
    nums = [rng.randint(1, 20) for _ in range(rng.randint(1, 10))]
    total = sum(nums)
    expected = any(
        2 * sum(x for i, x in enumerate(nums) if mask >> i & 1) == total
        for mask in range(1 << len(nums))
    )
    check(lambda: Solution().canPartition(nums), expected, inputs={"nums": nums})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
