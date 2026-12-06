import random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        param([2, 2, 1], 1, id="example-1"),
        param([4, 1, 2, 1, 2], 4, id="example-2"),
        param([1], 1, id="example-3"),
        param([0], 0, id="single-zero"),
        param([-7], -7, id="single-negative"),
        param([-1, 0, -1], 0, id="zero-is-single"),
        param([0, -30000, 30000, 0, 30000], -30000, id="extreme-values"),
    ],
)
def test_examples_and_signs(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus single 0, negative values, and the
    value bounds -30000 and 30000."""
    check(lambda: Solution().singleNumber(nums[:]), expected, inputs={"nums": nums})


def test_shuffled_pairs():
    """Brute-force check: 100 shuffled arrays of up to 159 values in [-30000, 30000] where every value but
    one appears twice."""
    rng = random.Random(136)
    solve = Solution().singleNumber
    for _ in range(100):
        values = rng.sample(range(-30000, 30001), rng.randint(1, 80))
        unique, *paired = values
        nums = [unique] + paired + paired
        rng.shuffle(nums)
        check(lambda: solve(nums[:]), unique, inputs={"nums": nums})


def test_near_maximum_length():
    """Performance: 29,999 values, pairs of -14999..-1 plus a single 30000 at the front."""
    nums = [30000] + list(range(-14999, 0)) * 2
    assert len(nums) == 29999
    check(lambda: Solution().singleNumber(nums[:]), 30000, inputs={"nums": nums})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
