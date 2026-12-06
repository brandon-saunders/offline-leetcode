from itertools import combinations_with_replacement

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(('a', 'b', 'expected'), [
    param([1, 3], [2], 2.0, id="example-1"),
    param([1, 2], [3, 4], 2.5, id="example-2"),
    param([], [1], 1.0, id="first-empty"),
    param([2], [], 2.0, id="second-empty"),
    param([], [-2, -1], -1.5, id="empty-and-even-negative"),
    param([0, 0], [0, 0], 0.0, id="all-zero"),
    param([-10**6], [10**6], 0.0, id="extreme-values"),
    param([1], [2, 3, 4, 5, 6], 3.5, id="short-before-long"),
    param([10], [1, 2, 3, 4], 3.0, id="short-after-long"),
    param([1, 2, 3], [4, 5, 6, 7], 4.0, id="disjoint-odd-total"),
])
def test_examples_and_boundaries(a, b, expected):
    """Examples and edge cases: the two LeetCode examples plus an empty array on either side, equal values,
    values at +-10^6, and arrays that do not overlap."""
    check(lambda: Solution().findMedianSortedArrays(a[:], b[:]), expected,
          inputs={"nums1": a, "nums2": b}, valid=lambda result: result == pytest.approx(expected))


def test_exhaustive_small_sorted_arrays():
    """Brute-force check: every pair of sorted arrays of length 0-3 over [-2, 0, 3] (skipping two empty
    arrays), compared against the median of the merged, sorted list."""
    arrays = [list(x) for n in range(4) for x in combinations_with_replacement([-2, 0, 3], n)]
    for a in arrays:
        for b in arrays:
            merged = sorted(a + b)
            if not merged:
                continue
            size = len(merged)
            expected = (merged[(size - 1) // 2] + merged[size // 2]) / 2
            check(lambda: Solution().findMedianSortedArrays(a[:], b[:]), expected, inputs={"nums1": a, "nums2": b})


def test_maximum_lengths():
    """Performance: two arrays of 1,000 elements, evens and odds from 0 to 1,999, which interleave fully;
    the median is 999.5."""
    a, b = list(range(0, 2000, 2)), list(range(1, 2000, 2))
    check(lambda: Solution().findMedianSortedArrays(a, b), 999.5, inputs={"nums1": a, "nums2": b})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
