import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('nums', 'expected'), [
    param([3, 4, 5, 1, 2], 1, id="example-1"),
    param([4, 5, 6, 7, 0, 1, 2], 0, id="example-2"),
    param([11, 13, 15, 17], 11, id="example-3"),
    param([1], 1, id="single-element", marks=hint("One element is the minimum. The loop while lo < hi must not run at all.")),
    param([2, 1], 1, id="two-rotated",
          marks=hint("mid = 0 and nums[mid] > nums[hi], so the minimum is right of mid: lo = mid + 1.")),
    param([-5000, 5000], -5000, id="two-sorted", marks=hint("Not rotated; the minimum is at index 0. Use hi = mid, not hi = mid - 1.")),
    param([5000, -5000], -5000, id="two-rotated-extremes", marks=hint("Rotated by one, with values at the bounds.")),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus one and two elements, rotated and not.

    - Compare nums[mid] with nums[hi]. If nums[mid] > nums[hi], the minimum is in (mid, hi], so lo = mid + 1; otherwise hi = mid.
    - Comparing with nums[lo] instead fails when the array is not rotated, like [11, 13, 15, 17].
    - Use while lo < hi and return nums[lo]. Using hi = mid - 1 can step past the minimum.
    """
    assert Solution().findMin(nums[:]) == expected


def test_every_rotation():
    """Brute-force check: every rotation of arrays of size 1-69 with distinct values, compared against the
    smallest value. The Message line shows the array.

    - Rotations by 0 (sorted) and by n - 1 (minimum at the last index) are the usual misses.
    - Return the value nums[lo], not the index lo.
    """
    for size in range(1, 70):
        ordered = list(range(-size, size, 2))
        for pivot in range(size):
            nums = ordered[pivot:] + ordered[:pivot]
            assert Solution().findMin(nums) == ordered[0], repr(nums)


def test_maximum_length():
    """Performance: 5,000 distinct values rotated by 0, 1, 2,500, and 4,999; the minimum is always -2,500.

    - min(nums) or a linear scan passes at this size, but the problem asks for O(log n) with binary search.
    - Pivot 4,999 puts the minimum at index 1 and pivot 1 puts it at the last index. Both ends of the search must be reachable.
    """
    ordered = list(range(-2500, 2500))
    for pivot in [0, 1, 2500, 4999]:
        assert Solution().findMin(ordered[pivot:] + ordered[:pivot]) == -2500


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
