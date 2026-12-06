from itertools import combinations_with_replacement

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('a', 'b', 'expected'), [
    param([1, 3], [2], 2.0, id="example-1"),
    param([1, 2], [3, 4], 2.5, id="example-2"),
    param([], [1], 1.0, id="first-empty",
          marks=hint("With nums1 empty, the median comes from nums2 alone. Binary search the shorter array, which is the empty one.")),
    param([2], [], 2.0, id="second-empty",
          marks=hint("With nums2 empty, swap so you binary search the shorter array, or the partition index goes out of range.")),
    param([], [-2, -1], -1.5, id="empty-and-even-negative",
          marks=hint("Even total length: average the two middle values, -2 and -1. Use true division so -1.5 is not floored.")),
    param([0, 0], [0, 0], 0.0, id="all-zero", marks=hint("Equal values on both sides must still give a valid partition.")),
    param([-10**6], [10**6], 0.0, id="extreme-values",
          marks=hint("The two values are -10^6 and 10^6. Sentinels for empty sides must be beyond these, like float('-inf') and float('inf').")),
    param([1], [2, 3, 4, 5, 6], 3.5, id="short-before-long",
          marks=hint("All of nums1 sits left of nums2. The partition takes all of nums1 and 2 elements of nums2 on the left.")),
    param([10], [1, 2, 3, 4], 3.0, id="short-after-long",
          marks=hint("nums1 lies entirely right of the median. The partition takes none of nums1 on the left.")),
    param([1, 2, 3], [4, 5, 6, 7], 4.0, id="disjoint-odd-total",
          marks=hint("Odd total length 7: the median is the largest value on the left side, 4, the first element of nums2.")),
])
def test_examples_and_boundaries(a, b, expected):
    """Examples and edge cases: the two LeetCode examples plus an empty array on either side, equal values,
    values at +-10^6, and arrays that do not overlap.

    - Binary search the shorter array. Searching the longer one makes j = half - i negative or larger than the other length.
    - Use -inf and +inf for the values left and right of a partition at the array ends. Indexing a[i - 1] at i = 0 wraps to the last element in Python.
    - For an even total, return (max(left values) + min(right values)) / 2 with true division. For an odd total, put the extra element on the left and return max(left values).
    """
    assert Solution().findMedianSortedArrays(a[:], b[:]) == pytest.approx(expected)


def test_exhaustive_small_sorted_arrays():
    """Brute-force check: every pair of sorted arrays of length 0-3 over [-2, 0, 3] (skipping two empty
    arrays), compared against the median of the merged, sorted list. The Message line shows the arrays.

    - Many pairs have one empty array or full overlap. Check both partition ends use the -inf/+inf sentinels.
    - Duplicates across arrays need <= in the partition test: a[i - 1] <= b[j] and b[j - 1] <= a[i]. Using < loops forever or picks a wrong split.
    - The comparison is exact. Return the average with / so 1.5 is not rounded to 1.
    """
    arrays = [list(x) for n in range(4) for x in combinations_with_replacement([-2, 0, 3], n)]
    for a in arrays:
        for b in arrays:
            merged = sorted(a + b)
            if not merged:
                continue
            size = len(merged)
            expected = (merged[(size - 1) // 2] + merged[size // 2]) / 2
            assert Solution().findMedianSortedArrays(a[:], b[:]) == expected, repr((a, b))


def test_maximum_lengths():
    """Performance: two arrays of 1,000 elements, evens and odds from 0 to 1,999, which interleave fully;
    the median is 999.5.

    - Merging is O(m + n) and passes at this size, but the intended solution is O(log(min(m, n))) by binary searching the partition.
    - Interleaved arrays force the partition to the middle of both. An off-by-one in half = (m + n + 1) // 2 shows up here.
    """
    assert Solution().findMedianSortedArrays(list(range(0, 2000, 2)), list(range(1, 2000, 2))) == 999.5


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
