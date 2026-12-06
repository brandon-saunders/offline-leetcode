import random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize('intervals, queries, expected', [
    param([[1,4],[2,4],[3,6],[4,4]], [2,3,4,5], [3,3,1,4], id="example-1"),
    param([[2,3],[2,5],[1,8],[20,25]], [2,19,5,22], [2,-1,4,6], id="example-2"),
    param([[1,1]], [1,2,1], [1,-1,1], id="duplicate-queries"),
    param([[1,10000000]], [10000000,1,5000000], [10000000]*3, id="max-range"),
    param([[2,3],[2,3]], [4,3,2,1], [-1,2,2,-1], id="queries-outside-both-sides"),
    param([[1,2],[2,3],[3,4],[4,4]], [4,3,2,1], [1,2,2,2], id="descending-queries"),
    param([[1,100],[2,3],[4,5]], [6,5,3,101], [100,2,2,-1], id="small-intervals-expire"),
])
def test_cases(intervals, queries, expected):
    """Examples and edge cases: the two LeetCode examples plus repeated queries, the full
    coordinate range, queries outside every interval, unsorted queries, and intervals that expire."""
    check(lambda: Solution().minInterval([x[:] for x in intervals], queries[:]), expected,
          inputs={"intervals": intervals, "queries": queries})


def test_scan_oracle():
    """Brute-force check: 150 random cases of 1-15 intervals on 1-30 and 20 queries on 1-35, compared
    against scanning every interval per query."""
    rng = random.Random(1851)
    for _ in range(150):
        intervals = [sorted(rng.choices(range(1,31),k=2)) for _ in range(rng.randint(1,15))]
        queries = [rng.randint(1,35) for _ in range(20)]
        expected = [min((b-a+1 for a,b in intervals if a <= q <= b),default=-1) for q in queries]
        check(lambda: Solution().minInterval(intervals, queries), expected,
              inputs={"intervals": intervals, "queries": queries})


def test_maximum_array_lengths():
    """Performance: 100,000 single-point intervals [i, i] and 100,000 queries in descending order; every answer is 1."""
    intervals = [[i,i] for i in range(1,100001)]
    queries = list(range(100000,0,-1))
    check(lambda: Solution().minInterval(intervals, queries), [1]*100000,
          inputs={"intervals": intervals, "queries": queries})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
