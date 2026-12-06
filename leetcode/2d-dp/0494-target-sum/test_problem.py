from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("nums", "target", "expected"), [
    param([1, 1, 1, 1, 1], 3, 5, id="example-1"),
    param([1], 1, 1, id="example-2"),
    param([1], -1, 1, id="negative-target", marks=hint("-1 is reachable with one minus sign.")),
    param([1], 0, 0, id="odd-gap", marks=hint("+1 or -1, never 0. (sum + target) is odd, so return 0.")),
    param([0], 0, 2, id="single-zero", marks=hint("+0 and -0 are two different sign choices, both giving 0.")),
    param([0, 0, 1], 1, 4, id="zeros-double", marks=hint("Each 0 doubles the count: 2 * 2 * 1 = 4.")),
    param([0, 1, 1], 0, 4, id="zero-and-pair", marks=hint("+1 -1 or -1 +1, times 2 for the zero.")),
    param([1, 2], -3, 1, id="all-minus", marks=hint("-1 - 2 = -3, one way.")),
    param([1, 2], -4, 0, id="below-range", marks=hint("|target| exceeds the sum 3, so 0. Check this before indexing.")),
    param([1, 2], 4, 0, id="above-range", marks=hint("|target| exceeds the sum 3, so 0.")),
    param([1000], -1000, 1, id="max-value-negative", marks=hint("One element at its max with a minus sign.")),
    param([1000], 1000, 1, id="max-value-positive", marks=hint("One element at its max with a plus sign.")),
    param([0] * 20, 0, 2**20, id="max-zeros", marks=hint("20 zeros: every one of the 2^20 sign choices works.")),
    param([0] * 20, -1, 0, id="zeros-unreachable", marks=hint("All zeros cannot reach -1.")),
    param([1] * 20, 0, 184756, id="max-ones-balanced", marks=hint("Ten plus and ten minus: C(20, 10) = 184,756.")),
])
def test_examples_and_boundaries(nums, target, expected):
    """Examples and edge cases: the two LeetCode examples plus negative and out-of-range targets, zeros,
    and 20-element arrays.

    - Return 0 if abs(target) > sum(nums) or (sum + target) is odd. Then count subsets that sum to (sum + target) // 2.
    - Zeros count twice (+0 and -0). ways[0] = 1 and the subset DP must include value 0, which doubles ways[0].
    - In the 1D subset DP, loop t downward so each number is used once. A negative goal must return 0, not index from the end.
    - Plain recursion is 2^20 (about a million) calls at n = 20. Memo by (index, running sum) or use the subset DP.
    """
    assert Solution().findTargetSumWays(nums, target) == expected


def test_sign_assignments_directly():
    """Brute-force check: 130 seeded random arrays of 1-8 values from 0-4 with targets -20 to 20, compared
    against trying every sign assignment. The Message line shows (nums, target).

    - Too low with zeros in nums: the zero is counted once instead of twice.
    - Wrong for negative targets: check abs(target) and that (sum + target) // 2 is not negative.
    """
    rng = Random(494)
    for _ in range(130):
        nums = [rng.randrange(5) for _ in range(rng.randint(1, 8))]
        target = rng.randint(-20, 20)
        expected = sum(
            sum(sign * value for sign, value in zip(signs, nums)) == target
            for signs in product((-1, 1), repeat=len(nums))
        )
        assert Solution().findTargetSumWays(nums, target) == expected, repr((nums, target))


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
