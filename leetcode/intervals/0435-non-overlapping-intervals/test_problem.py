import random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize('intervals, expected', [
    param([[1,2],[2,3],[3,4],[1,3]], 1, id="example-1"),
    param([[1,2],[1,2],[1,2]], 2, id="example-2"),
    param([[1,2],[2,3]], 0, id="example-3"),
    param([[-50000,50000]], 0, id="single-interval", marks=hint("One interval has nothing to overlap, so nothing is removed.")),
    param([[-5,-3],[-3,-1],[-4,-2]], 1, id="negative-coordinates", marks=hint("Negative endpoints work the same way; removing [-4,-2] leaves two touching intervals.")),
    param([[0,10],[1,2],[2,3],[3,4]], 1, id="long-interval-covers-chain", marks=hint("Remove the one long interval, not the three short ones it covers.")),
    param([[0,5],[1,4],[2,3]], 2, id="nested", marks=hint("Three nested intervals all overlap each other, so only the innermost one [2,3] stays.")),
    param([[1,4],[2,4],[4,5]], 1, id="shared-end", marks=hint("[1,4] and [2,4] share an end and overlap; [4,5] only touches at 4 and stays.")),
])
def test_cases(intervals, expected):
    """Examples and edge cases: the three LeetCode examples plus one interval, negative coordinates,
    a long interval covering short ones, nested intervals, and intervals sharing an end.

    - Sort by end time and keep the interval that ends first. Sorting by start and keeping the earlier one removes the wrong interval when a long one starts first.
    - Intervals that only share an endpoint do not overlap. Keep the next interval when start >= last kept end.
    - Return the number removed, not the number kept.
    """
    assert Solution().eraseOverlapIntervals([x[:] for x in intervals]) == expected


def test_subset_oracle():
    """Brute-force check: 100 random sets of 1-8 intervals with endpoints in -5..5, compared against
    trying every subset and keeping the largest non-overlapping one. The Message line shows the intervals.

    - The greedy choice is the interval with the smallest end. Breaking ties by start or picking the shortest interval can fail here.
    - After skipping an overlapping interval, do not update the last kept end to its end.
    - Duplicates are common in this range. Only one copy of a repeated interval can stay.
    """
    rng = random.Random(435)
    for _ in range(100):
        intervals = [sorted(rng.sample(range(-5,6),2)) for _ in range(rng.randint(1,8))]
        best = 0
        for mask in range(1 << len(intervals)):
            chosen = sorted(intervals[i] for i in range(len(intervals)) if mask >> i & 1)
            if all(a[1] <= b[0] for a,b in zip(chosen,chosen[1:])):
                best = max(best,len(chosen))
        assert Solution().eraseOverlapIntervals([x[:] for x in intervals]) == len(intervals)-best, repr(intervals)


def test_large_duplicate_input():
    """Performance: 100,000 copies of [-50000, 50000]; all but one must go, so the answer is 99,999.

    - A DP over pairs of intervals is O(n^2) and too slow here. Sort by end once and scan in O(n log n).
    - Starting the last kept end at 0 or another fixed value breaks on negative coordinates. Start from the first interval's end or negative infinity.
    """
    assert Solution().eraseOverlapIntervals([[-50000,50000] for _ in range(100000)]) == 99999


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
