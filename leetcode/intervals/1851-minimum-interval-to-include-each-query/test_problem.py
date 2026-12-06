import random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize('intervals, queries, expected', [
    param([[1,4],[2,4],[3,6],[4,4]], [2,3,4,5], [3,3,1,4], id="example-1"),
    param([[2,3],[2,5],[1,8],[20,25]], [2,19,5,22], [2,-1,4,6], id="example-2"),
    param([[1,1]], [1,2,1], [1,-1,1], id="duplicate-queries", marks=hint("The same query value appears twice and gets the same answer each time; 2 is outside [1,1], so -1.")),
    param([[1,10000000]], [10000000,1,5000000], [10000000]*3, id="max-range", marks=hint("Size counts both endpoints: 10^7 - 1 + 1 = 10^7. Both endpoints are inside the interval.")),
    param([[2,3],[2,3]], [4,3,2,1], [-1,2,2,-1], id="queries-outside-both-sides", marks=hint("Queries 1 and 4 fall outside every interval and get -1; answers must follow the original query order.")),
    param([[1,2],[2,3],[3,4],[4,4]], [4,3,2,1], [1,2,2,2], id="descending-queries", marks=hint("Queries arrive in descending order; sort a copy with original indexes and write each answer back to its slot.")),
    param([[1,100],[2,3],[4,5]], [6,5,3,101], [100,2,2,-1], id="small-intervals-expire", marks=hint("At query 6 the small intervals have ended; pop heap entries with right < 6 so [1,100] answers 100.")),
])
def test_cases(intervals, queries, expected):
    """Examples and edge cases: the two LeetCode examples plus repeated queries, the full
    coordinate range, queries outside every interval, unsorted queries, and intervals that expire.

    - Interval size is right - left + 1, not right - left.
    - Process queries in sorted order but store answers at each query's original index.
    - Before reading the heap top for query q, pop every entry whose right end is < q. An empty heap means -1.
    """
    assert Solution().minInterval([x[:] for x in intervals],queries[:]) == expected


def test_scan_oracle():
    """Brute-force check: 150 random cases of 1-15 intervals on 1-30 and 20 queries on 1-35, compared
    against scanning every interval per query. The Message line shows (intervals, queries).

    - Push an interval onto the heap when left <= q, and only drop it once right < q. Both endpoints are inclusive.
    - Repeated query values must not double-advance the interval pointer or pop valid intervals.
    - Queries above 30 are outside every interval and must return -1.
    """
    rng = random.Random(1851)
    for _ in range(150):
        intervals = [sorted(rng.choices(range(1,31),k=2)) for _ in range(rng.randint(1,15))]
        queries = [rng.randint(1,35) for _ in range(20)]
        expected = [min((b-a+1 for a,b in intervals if a <= q <= b),default=-1) for q in queries]
        assert Solution().minInterval(intervals,queries) == expected, repr((intervals, queries))


def test_maximum_array_lengths():
    """Performance: 100,000 single-point intervals [i, i] and 100,000 queries in descending order; every answer is 1.

    - Scanning all intervals for each query is O(n * q), 10^10 steps here. Sort intervals and queries and use a min-heap for O((n + q) log n).
    - Single-point intervals have size 1. Computing right - left gives 0.
    """
    intervals = [[i,i] for i in range(1,100001)]
    queries = list(range(100000,0,-1))
    assert Solution().minInterval(intervals,queries) == [1]*100000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
