import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('nums', 'target', 'expected'), [
    param([4, 5, 6, 7, 0, 1, 2], 0, 4, id="example-1"),
    param([4, 5, 6, 7, 0, 1, 2], 3, -1, id="example-2"),
    param([1], 0, -1, id="example-3"),
    param([1], 1, 0, id="single-found", marks=hint("One element equal to the target is at index 0. The loop must run while lo <= hi.")),
    param([2, 1], 1, 1, id="two-rotated-right",
          marks=hint("With two elements, mid = 0 and nums[lo] == nums[mid]. Use <= in nums[lo] <= nums[mid] to call the left half sorted.")),
    param([2, 1], 2, 0, id="two-rotated-left", marks=hint("The target is at lo == mid.")),
    param([-10000, 10000], -10000, 0, id="extreme-values", marks=hint("A two-element array that is not rotated, with values at the bounds.")),
])
def test_examples_and_boundaries(nums, target, expected):
    """Examples and edge cases: the three LeetCode examples plus single elements, two-element rotations, and
    values at +-10^4.

    - At each step one half is sorted. If nums[lo] <= nums[mid], the left half is sorted; check lo..mid with nums[lo] <= target < nums[mid].
    - Use <= in nums[lo] <= nums[mid]. With < the two-element case [2, 1] picks the wrong half.
    - Return the index in the original array, not an offset from the rotation point.
    """
    assert Solution().search(nums[:], target) == expected


def test_every_rotation_and_target():
    """Brute-force check: every rotation of arrays of size 1-30 (distinct even-spaced values), with every
    target from just below the smallest to just above the largest, compared against list.index.
    The Message line shows the array and target.

    - Targets between values and outside the range must return -1. Check the loop ends when lo > hi.
    - A rotation point at index 0 or n - 1 is a common miss. Test the boundary checks nums[lo] <= target and target <= nums[hi].
    - Two-element windows make lo == mid. Use nums[lo] <= nums[mid] to call the left half sorted; < picks the wrong half.
    """
    for size in range(1, 31):
        ordered = list(range(-size, size, 2))
        for pivot in range(size):
            nums = ordered[pivot:] + ordered[:pivot]
            for target in range(-size - 1, size + 1):
                expected = nums.index(target) if target in nums else -1
                assert Solution().search(nums[:], target) == expected, repr((nums, target))


def test_maximum_length():
    """Performance: 5,000 values rotated so the minimum is near the end, searched for five targets, two of
    which are absent (+-10,000). The Message line shows the target.

    - A linear scan passes at this size, but the problem asks for O(log n). Use one binary search that picks the sorted half each step.
    - The rotation puts 2499 at index 0 and -2500 at index 1. Check the first comparison on the left half.
    """
    nums = list(range(-2500, 2500))
    nums = nums[4999:] + nums[:4999]
    for target in [-10000, -2500, 0, 2499, 10000]:
        expected = nums.index(target) if target in nums else -1
        assert Solution().search(nums[:], target) == expected, repr(target)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
