import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('nums', 'target', 'expected'), [
    param([-1, 0, 3, 5, 9, 12], 9, 4, id="example-1"),
    param([-1, 0, 3, 5, 9, 12], 2, -1, id="example-2"),
    param([5], 5, 0, id="single-found", marks=hint("One element equal to target: the loop must run once with left == right.")),
    param([5], 4, -1, id="single-below", marks=hint("Target smaller than the only element; return -1 without indexing out of range.")),
    param([5], 6, -1, id="single-above", marks=hint("Target larger than the only element; return -1 without indexing out of range.")),
    param([1, 3], 1, 0, id="two-first", marks=hint("Target at index 0 of two elements; mid starts at 0.")),
    param([1, 3], 3, 1, id="two-last", marks=hint("Target at the last index; the loop must still check when left == right == 1.")),
    param([1, 3], 2, -1, id="two-between", marks=hint("Target falls between the two values, so it is absent.")),
    param([-9999, 9999], -9999, 0, id="min-value", marks=hint("Target at the smallest allowed value, at index 0.")),
    param([-9999, 9999], 9999, 1, id="max-value", marks=hint("Target at the largest allowed value, at the last index.")),
])
def test_examples_and_boundaries(nums, target, expected):
    """Examples and edge cases: the two LeetCode examples plus one- and two-element arrays with the
    target at either end, between values, or outside the range.

    - Use an inclusive interval with while left <= right. With left < right, a target at the last remaining index is never checked.
    - Move left = mid + 1 and right = mid - 1. Setting left = mid can loop forever on two elements.
    - Return -1 when the loop ends, not left or mid.
    """
    assert Solution().search(nums[:], target) == expected


def test_every_target_in_and_around_small_arrays():
    """Brute-force check: sorted arrays of even steps for sizes 1-59, every target from one below the
    minimum to one above the maximum, compared against list.index. The Message line shows (nums, target).

    - A one-element array like [-1] fails when the loop is while left < right; the only element is never compared.
    - Targets between two stored values must return -1; check that the loop ends instead of cycling.
    - Targets just outside the range (below nums[0], above nums[-1]) must not read nums[-1] or past the end.
    - Return the index of the match, not the value.
    """
    for size in range(1, 60):
        nums = list(range(-size, size, 2))
        for target in range(-size - 1, size + 1):
            expected = nums.index(target) if target in nums else -1
            assert Solution().search(nums[:], target) == expected, repr((nums, target))


def test_maximum_length():
    """Performance: 10,000 sorted values from -9999 to 9999, searching the first, last, a missing, and a
    middle value.

    - The problem asks for O(log n). A linear scan passes on speed here but defeats the point; halve the interval each step.
    - The first and last elements (index 0 and 9999) are reached only when the interval shrinks to one slot, so the loop needs left <= right.
    """
    nums = list(range(-9999, 10000, 2))
    for target, expected in [(-9999, 0), (9999, 9999), (0, -1), (1, 5000)]:
        assert Solution().search(nums[:], target) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
