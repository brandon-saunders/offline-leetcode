import random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_erase(intervals, expected):
    check(lambda: Solution().eraseOverlapIntervals([x[:] for x in intervals]), expected,
          inputs={"intervals": intervals})


@pytest.mark.parametrize('intervals, expected', [
    param([[1,2],[2,3],[3,4],[1,3]], 1, id="example-1"),
    param([[1,2],[1,2],[1,2]], 2, id="example-2"),
    param([[1,2],[2,3]], 0, id="example-3"),
    param([[-50000,50000]], 0, id="single-interval"),
    param([[-5,-3],[-3,-1],[-4,-2]], 1, id="negative-coordinates"),
    param([[0,10],[1,2],[2,3],[3,4]], 1, id="long-interval-covers-chain"),
    param([[0,5],[1,4],[2,3]], 2, id="nested"),
    param([[1,4],[2,4],[4,5]], 1, id="shared-end"),
])
def test_cases(intervals, expected):
    """Examples and edge cases: the three LeetCode examples plus one interval, negative coordinates,
    a long interval covering short ones, nested intervals, and intervals sharing an end."""
    check_erase(intervals, expected)


def test_subset_oracle():
    """Brute-force check: 100 random sets of 1-8 intervals with endpoints in -5..5, compared against
    trying every subset and keeping the largest non-overlapping one."""
    rng = random.Random(435)
    for _ in range(100):
        intervals = [sorted(rng.sample(range(-5,6),2)) for _ in range(rng.randint(1,8))]
        best = 0
        for mask in range(1 << len(intervals)):
            chosen = sorted(intervals[i] for i in range(len(intervals)) if mask >> i & 1)
            if all(a[1] <= b[0] for a,b in zip(chosen,chosen[1:])):
                best = max(best,len(chosen))
        check_erase(intervals, len(intervals) - best)


def test_large_duplicate_input():
    """Performance: 100,000 copies of [-50000, 50000]; all but one must go, so the answer is 99,999."""
    intervals = [[-50000,50000] for _ in range(100000)]
    check(lambda: Solution().eraseOverlapIntervals(intervals), 99999, inputs={"intervals": intervals})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
