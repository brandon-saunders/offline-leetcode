import random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        param([3, 0, 1], 2, id="example-1"),
        param([0, 1], 2, id="example-2"),
        param([9, 6, 4, 2, 3, 5, 7, 0, 1], 8, id="example-3"),
        param([0], 1, id="single-zero"),
        param([1], 0, id="single-one"),
        param([1, 2, 3], 0, id="missing-zero"),
    ],
)
def test_examples_and_endpoints(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus one-element arrays and a missing 0. The
    range is [0, n] where n = len(nums), so n itself can be the missing value."""
    check(lambda: Solution().missingNumber(nums[:]), expected, inputs={"nums": nums})


def test_every_small_missing_value():
    """Brute-force check: every n from 1 to 34 and every missing value from 0 to n, with the rest shuffled."""
    rng = random.Random(268)
    solve = Solution().missingNumber
    for n in range(1, 35):
        for missing in range(n + 1):
            nums = [value for value in range(n + 1) if value != missing]
            rng.shuffle(nums)
            check(lambda: solve(nums[:]), missing, inputs={"nums": nums})


@pytest.mark.parametrize("missing", [0, 5432, 10000])
def test_maximum_length(missing):
    """Performance: 10,000 values in descending order with 0, 5432, or 10000 missing."""
    nums = [value for value in range(10001) if value != missing][::-1]
    check(lambda: Solution().missingNumber(nums[:]), missing, inputs={"nums": nums})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
