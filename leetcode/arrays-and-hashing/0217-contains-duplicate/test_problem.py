from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("nums", "expected"), [
    param([1, 2, 3, 1], True, id="example-1"), param([1, 2, 3, 4], False, id="example-2"),
    param([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True, id="example-3"),
    param([0], False, id="single"),
    param([0, 0], True, id="two-zeros"),
    param([-1, 2, -1], True, id="negative-repeat"),
    param([-10**9, 0, 10**9], False, id="extreme-distinct"),
    param([1, 2], False, id="two-distinct"),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus one element, two zeros, a negative
    repeat, extreme values, and two distinct values. The result must be the bool True or False."""
    check(lambda: Solution().containsDuplicate(nums[:]), expected, inputs={"nums": nums})


def test_generated_against_pairs():
    """Brute-force check: 200 random lists of 1-49 values from -50 to 50, compared against checking every
    pair."""
    rng = Random(217)
    for _ in range(200):
        nums = [rng.randrange(-50, 51) for _ in range(rng.randrange(1, 50))]
        expected = any(nums[i] == nums[j] for i in range(len(nums)) for j in range(i))
        check(lambda: Solution().containsDuplicate(nums), expected, inputs={"nums": nums})


def test_maximum_length():
    """Performance: 100,000 distinct values (False), then 0..99,998 plus a second 0 at the end (True)."""
    distinct = list(range(100000))
    check(lambda: Solution().containsDuplicate(distinct), False, inputs={"nums": distinct})
    repeated = list(range(99999)) + [0]
    check(lambda: Solution().containsDuplicate(repeated), True, inputs={"nums": repeated})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
