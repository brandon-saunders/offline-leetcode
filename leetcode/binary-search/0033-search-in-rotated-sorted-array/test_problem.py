import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(('nums', 'target', 'expected'), [
    param([4, 5, 6, 7, 0, 1, 2], 0, 4, id="example-1"),
    param([4, 5, 6, 7, 0, 1, 2], 3, -1, id="example-2"),
    param([1], 0, -1, id="example-3"),
    param([1], 1, 0, id="single-found"),
    param([2, 1], 1, 1, id="two-rotated-right"),
    param([2, 1], 2, 0, id="two-rotated-left"),
    param([-10000, 10000], -10000, 0, id="extreme-values"),
])
def test_examples_and_boundaries(nums, target, expected):
    """Examples and edge cases: the three LeetCode examples plus single elements, two-element rotations, and
    values at +-10^4."""
    check(lambda: Solution().search(nums[:], target), expected, inputs={"nums": nums, "target": target})


def test_every_rotation_and_target():
    """Brute-force check: every rotation of arrays of size 1-30 (distinct even-spaced values), with every
    target from just below the smallest to just above the largest, compared against list.index."""
    for size in range(1, 31):
        ordered = list(range(-size, size, 2))
        for pivot in range(size):
            nums = ordered[pivot:] + ordered[:pivot]
            for target in range(-size - 1, size + 1):
                expected = nums.index(target) if target in nums else -1
                check(lambda: Solution().search(nums[:], target), expected, inputs={"nums": nums, "target": target})


def test_maximum_length():
    """Performance: 5,000 values rotated so the minimum is near the end, searched for five targets, two of
    which are absent (+-10,000)."""
    nums = list(range(-2500, 2500))
    nums = nums[4999:] + nums[:4999]
    for target in [-10000, -2500, 0, 2499, 10000]:
        expected = nums.index(target) if target in nums else -1
        check(lambda: Solution().search(nums[:], target), expected, inputs={"nums": nums, "target": target})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
