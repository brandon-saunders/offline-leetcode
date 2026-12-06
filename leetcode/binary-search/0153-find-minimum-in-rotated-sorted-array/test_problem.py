import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(('nums', 'expected'), [
    param([3, 4, 5, 1, 2], 1, id="example-1"),
    param([4, 5, 6, 7, 0, 1, 2], 0, id="example-2"),
    param([11, 13, 15, 17], 11, id="example-3"),
    param([1], 1, id="single-element"),
    param([2, 1], 1, id="two-rotated"),
    param([-5000, 5000], -5000, id="two-sorted"),
    param([5000, -5000], -5000, id="two-rotated-extremes"),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus one and two elements, rotated and not."""
    check(lambda: Solution().findMin(nums[:]), expected, inputs={"nums": nums})


def test_every_rotation():
    """Brute-force check: every rotation of arrays of size 1-69 with distinct values, compared against the
    smallest value."""
    for size in range(1, 70):
        ordered = list(range(-size, size, 2))
        for pivot in range(size):
            nums = ordered[pivot:] + ordered[:pivot]
            check(lambda: Solution().findMin(nums), ordered[0], inputs={"nums": nums})


def test_maximum_length():
    """Performance: 5,000 distinct values rotated by 0, 1, 2,500, and 4,999; the minimum is always -2,500."""
    ordered = list(range(-2500, 2500))
    for pivot in [0, 1, 2500, 4999]:
        nums = ordered[pivot:] + ordered[:pivot]
        check(lambda: Solution().findMin(nums), -2500, inputs={"nums": nums})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
