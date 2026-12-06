import random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        param([3, 0, 1], 2, id="example-1"),
        param([0, 1], 2, id="example-2"),
        param([9, 6, 4, 2, 3, 5, 7, 0, 1], 8, id="example-3"),
        param([0], 1, id="single-zero", marks=hint("n = 1 and 0 is present, so the missing value is n itself, 1.")),
        param([1], 0, id="single-one", marks=hint("n = 1 and 1 is present, so 0 is missing.")),
        param([1, 2, 3], 0, id="missing-zero", marks=hint("0 is missing and n = 3 is present, so the answer is the low endpoint.")),
    ],
)
def test_examples_and_endpoints(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus one-element arrays and a missing 0. The
    range is [0, n] where n = len(nums), so n itself can be the missing value.

    - Include n in the range. Starting the XOR (or the expected sum) at 0 instead of len(nums) misses the case where n is absent.
    - With the sum formula, the expected total is n * (n + 1) // 2 for the range 0..n, not (n - 1) * n // 2.
    - The input is not sorted; do not assume nums[i] == i up to the gap.
    """
    assert Solution().missingNumber(nums) == expected


def test_every_small_missing_value():
    """Brute-force check: every n from 1 to 34 and every missing value from 0 to n, with the rest shuffled.
    The Message line shows (n, missing).

    - Both endpoints matter: missing = 0 and missing = n. Check that your loop covers index n, not just 0..n-1.
    - Sorting and scanning for nums[i] != i works but must return n when no gap is found.
    """
    rng = random.Random(268)
    solve = Solution().missingNumber
    for n in range(1, 35):
        for missing in range(n + 1):
            nums = [value for value in range(n + 1) if value != missing]
            rng.shuffle(nums)
            assert solve(nums) == missing, (n, missing)


@pytest.mark.parametrize("missing", [0, 5432, 10000])
def test_maximum_length(missing):
    """Performance: 10,000 values in descending order with 0, 5432, or 10000 missing.

    - XOR or a sum in one pass is O(n). Checking `i in nums` for each i is O(n^2), about 10^8 steps here.
    - The missing value can be 10000, which equals len(nums).
    """
    nums = [value for value in range(10001) if value != missing][::-1]
    assert Solution().missingNumber(nums) == missing


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
