from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("nums", "target", "expected"), [
    param([1, 1, 1, 1, 1], 3, 5, id="example-1"),
    param([1], 1, 1, id="example-2"),
    param([1], -1, 1, id="negative-target"),
    param([1], 0, 0, id="odd-gap"),
    param([0], 0, 2, id="single-zero"),
    param([0, 0, 1], 1, 4, id="zeros-double"),
    param([0, 1, 1], 0, 4, id="zero-and-pair"),
    param([1, 2], -3, 1, id="all-minus"),
    param([1, 2], -4, 0, id="below-range"),
    param([1, 2], 4, 0, id="above-range"),
    param([1000], -1000, 1, id="max-value-negative"),
    param([1000], 1000, 1, id="max-value-positive"),
    param([0] * 20, 0, 2**20, id="max-zeros"),
    param([0] * 20, -1, 0, id="zeros-unreachable"),
    param([1] * 20, 0, 184756, id="max-ones-balanced"),
])
def test_examples_and_boundaries(nums, target, expected):
    """Examples and edge cases: the two LeetCode examples plus negative and out-of-range targets, zeros,
    and 20-element arrays."""
    check(lambda: Solution().findTargetSumWays(nums, target), expected, inputs={"nums": nums, "target": target})


def test_sign_assignments_directly():
    """Brute-force check: 130 seeded random arrays of 1-8 values from 0-4 with targets -20 to 20, compared
    against trying every sign assignment."""
    rng = Random(494)
    for _ in range(130):
        nums = [rng.randrange(5) for _ in range(rng.randint(1, 8))]
        target = rng.randint(-20, 20)
        expected = sum(
            sum(sign * value for sign, value in zip(signs, nums)) == target
            for signs in product((-1, 1), repeat=len(nums))
        )
        check(lambda: Solution().findTargetSumWays(nums, target), expected,
              inputs={"nums": nums, "target": target})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
