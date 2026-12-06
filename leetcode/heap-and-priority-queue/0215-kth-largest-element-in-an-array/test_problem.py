from random import Random
import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("nums,k,expected", [
    param([3,2,1,5,6,4],2,5, id="example-1"),
    param([3,2,3,1,2,4,5,5,6],4,4, id="example-2"),
    param([7],1,7, id="single-element", marks=hint("One element is the 1st largest.")),
    param([-10000,10000],1,10000, id="k-is-1", marks=hint("k = 1 is the maximum.")),
    param([-10000,10000],2,-10000, id="k-is-n", marks=hint("k = len(nums) is the minimum.")),
    param([5,5,5,1],3,5, id="duplicates-count", marks=hint("Duplicates count separately: the 3rd largest of 5,5,5,1 is 5, not 1.")),
    param([-8,-2,-5,-2],3,-5, id="all-negative", marks=hint("Sorted descending: -2, -2, -5, -8, so the 3rd largest is -5.")),
])
def test_examples_and_edges(nums, k, expected):
    """Examples and edge cases: the two LeetCode examples plus one element, k = 1, k = n, duplicates,
    and negative values.

    - The kth largest counts duplicates. Do not deduplicate with a set.
    - With a min-heap, keep exactly k elements and return heap[0]. Keeping k + 1 or k - 1 shifts the answer by one rank.
    - kth largest is index k - 1 in descending order, or index n - k in ascending order.
    """
    assert Solution().findKthLargest(nums[:], k) == expected

def test_seeded_ranks():
    """Brute-force check: 54 seeded arrays of length 1-54 with values -12 to 12, for k = 1, k = n, and
    the middle rank, compared against sorting. The Message line shows the array and k.

    - Small value ranges mean many duplicates. A quickselect with a two-way partition can loop or pick the wrong side when values equal the pivot.
    - k = n and k = 1 are the ends; check the boundary index after partitioning.
    """
    rng = Random(215)
    for size in range(1, 55):
        values = [rng.randrange(-12,13) for _ in range(size)]
        for k in {1, size, (size+1)//2}:
            assert Solution().findKthLargest(values[:], k) == sorted(values, reverse=True)[k-1], repr((values, k))

def test_maximum_length():
    """Performance: 100,000 numbers, half 10,000 and half -10,000, with k = 50,001; the answer is -10,000.

    - A heap of size k is O(n log k) and passes. Quickselect with a fixed pivot and two-way partition goes O(n^2) on this many duplicates.
    - Use a three-way partition (less, equal, greater) or a random pivot if you use quickselect.
    - A recursive quickselect can hit the recursion limit here; loop instead.
    """
    assert Solution().findKthLargest([10000] * 50000 + [-10000] * 50000, 50001) == -10000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
