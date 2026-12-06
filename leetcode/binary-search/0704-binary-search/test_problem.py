import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(('nums', 'target', 'expected'), [
    param([-1, 0, 3, 5, 9, 12], 9, 4, id="example-1"),
    param([-1, 0, 3, 5, 9, 12], 2, -1, id="example-2"),
    param([5], 5, 0, id="single-found"),
    param([5], 4, -1, id="single-below"),
    param([5], 6, -1, id="single-above"),
    param([1, 3], 1, 0, id="two-first"),
    param([1, 3], 3, 1, id="two-last"),
    param([1, 3], 2, -1, id="two-between"),
    param([-9999, 9999], -9999, 0, id="min-value"),
    param([-9999, 9999], 9999, 1, id="max-value"),
])
def test_examples_and_boundaries(nums, target, expected):
    """Examples and edge cases: the two LeetCode examples plus one- and two-element arrays with the
    target at either end, between values, or outside the range."""
    check(lambda: Solution().search(nums[:], target), expected, inputs={"nums": nums, "target": target})


def test_every_target_in_and_around_small_arrays():
    """Brute-force check: sorted arrays of even steps for sizes 1-59, every target from one below the
    minimum to one above the maximum, compared against list.index."""
    for size in range(1, 60):
        nums = list(range(-size, size, 2))
        for target in range(-size - 1, size + 1):
            expected = nums.index(target) if target in nums else -1
            check(lambda: Solution().search(nums[:], target), expected, inputs={"nums": nums, "target": target})


def test_maximum_length():
    """Performance: 10,000 sorted values from -9999 to 9999, searching the first, last, a missing, and a
    middle value."""
    nums = list(range(-9999, 10000, 2))
    for target, expected in [(-9999, 0), (9999, 9999), (0, -1), (1, 5000)]:
        check(lambda: Solution().search(nums[:], target), expected, inputs={"nums": nums, "target": target})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
