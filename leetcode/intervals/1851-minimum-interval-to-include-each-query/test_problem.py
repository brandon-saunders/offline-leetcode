import random

import pytest

from problem import Solution


@pytest.mark.parametrize('intervals, queries, expected', [
    ([[1,4],[2,4],[3,6],[4,4]], [2,3,4,5], [3,3,1,4]),
    ([[2,3],[2,5],[1,8],[20,25]], [2,19,5,22], [2,-1,4,6]),
    ([[1,1]], [1,2,1], [1,-1,1]),
    ([[1,10000000]], [10000000,1,5000000], [10000000]*3),
    ([[2,3],[2,3]], [4,3,2,1], [-1,2,2,-1]),
    ([[1,2],[2,3],[3,4],[4,4]], [4,3,2,1], [1,2,2,2]),
    ([[1,100],[2,3],[4,5]], [6,5,3,101], [100,2,2,-1]),
])
def test_cases(intervals, queries, expected):
    assert Solution().minInterval([x[:] for x in intervals],queries[:]) == expected


def test_scan_oracle():
    rng = random.Random(1851)
    for _ in range(150):
        intervals = [sorted(rng.choices(range(1,31),k=2)) for _ in range(rng.randint(1,15))]
        queries = [rng.randint(1,35) for _ in range(20)]
        expected = [min((b-a+1 for a,b in intervals if a <= q <= b),default=-1) for q in queries]
        assert Solution().minInterval(intervals,queries) == expected


def test_maximum_array_lengths():
    intervals = [[i,i] for i in range(1,100001)]
    queries = list(range(100000,0,-1))
    assert Solution().minInterval(intervals,queries) == [1]*100000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
