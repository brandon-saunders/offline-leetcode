from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_kth(nums, k, expected):
    check(lambda: Solution().findKthLargest(nums[:], k), expected, inputs={"nums": nums, "k": k})


@pytest.mark.parametrize("nums,k,expected", [
    param([3,2,1,5,6,4],2,5, id="example-1"),
    param([3,2,3,1,2,4,5,5,6],4,4, id="example-2"),
    param([7],1,7, id="single-element"),
    param([-10000,10000],1,10000, id="k-is-1"),
    param([-10000,10000],2,-10000, id="k-is-n"),
    param([5,5,5,1],3,5, id="duplicates-count"),
    param([-8,-2,-5,-2],3,-5, id="all-negative"),
])
def test_examples_and_edges(nums, k, expected):
    """Examples and edge cases: the two LeetCode examples plus one element, k = 1, k = n, duplicates,
    and negative values."""
    check_kth(nums, k, expected)

def test_seeded_ranks():
    """Brute-force check: 54 seeded arrays of length 1-54 with values -12 to 12, for k = 1, k = n, and
    the middle rank, compared against sorting."""
    rng = Random(215)
    for size in range(1, 55):
        values = [rng.randrange(-12,13) for _ in range(size)]
        for k in {1, size, (size+1)//2}:
            check_kth(values, k, sorted(values, reverse=True)[k-1])

def test_maximum_length():
    """Performance: 100,000 numbers, half 10,000 and half -10,000, with k = 50,001; the answer is -10,000."""
    check_kth([10000] * 50000 + [-10000] * 50000, 50001, -10000)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
