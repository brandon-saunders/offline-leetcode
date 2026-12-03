import random

import pytest

from problem import Solution


@pytest.mark.parametrize('intervals, expected', [
    ([[1,2],[2,3],[3,4],[1,3]], 1),
    ([[1,2],[1,2],[1,2]], 2),
    ([[1,2],[2,3]], 0),
    ([[-50000,50000]], 0),
    ([[-5,-3],[-3,-1],[-4,-2]], 1),
    ([[0,10],[1,2],[2,3],[3,4]], 1),
    ([[0,5],[1,4],[2,3]], 2),
    ([[1,4],[2,4],[4,5]], 1),
])
def test_cases(intervals, expected):
    assert Solution().eraseOverlapIntervals([x[:] for x in intervals]) == expected


def test_subset_oracle():
    rng = random.Random(435)
    for _ in range(100):
        intervals = [sorted(rng.sample(range(-5,6),2)) for _ in range(rng.randint(1,8))]
        best = 0
        for mask in range(1 << len(intervals)):
            chosen = sorted(intervals[i] for i in range(len(intervals)) if mask >> i & 1)
            if all(a[1] <= b[0] for a,b in zip(chosen,chosen[1:])):
                best = max(best,len(chosen))
        assert Solution().eraseOverlapIntervals([x[:] for x in intervals]) == len(intervals)-best


def test_large_duplicate_input():
    assert Solution().eraseOverlapIntervals([[-50000,50000] for _ in range(100000)]) == 99999


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
