import random

import pytest

from problem import Solution


@pytest.mark.parametrize('intervals, expected', [
    ([[1,3],[2,6],[8,10],[15,18]], [[1,6],[8,10],[15,18]]),
    ([[1,4],[4,5]], [[1,5]]),
    ([[4,7],[1,4]], [[1,7]]),
    ([[0,0]], [[0,0]]),
    ([[1,10],[2,3],[4,5],[1,10]], [[1,10]]),
    ([[4,5],[0,1],[1,2],[2,4]], [[0,5]]),
    ([[0,0],[2,2],[1,1]], [[0,0],[1,1],[2,2]]),
])
def test_cases(intervals, expected):
    actual = Solution().merge([x[:] for x in intervals])
    assert sorted(actual) == expected


def test_small_union_oracle():
    rng = random.Random(56)
    for _ in range(120):
        intervals = [sorted(rng.choices(range(9), k=2)) for _ in range(rng.randint(1,12))]
        actual = sorted(Solution().merge([x[:] for x in intervals]))
        assert all(len(x) == 2 and x[0] <= x[1] for x in actual)
        assert all(a[1] < b[0] for a, b in zip(actual, actual[1:]))
        # Half-integer samples also detect mistakenly filling a gap between integers.
        wanted = {t for t in range(17) if any(2*a <= t <= 2*b for a,b in intervals)}
        got = {t for t in range(17) if any(2*a <= t <= 2*b for a,b in actual)}
        assert got == wanted


def test_long_touching_chain():
    intervals = [[i,i+1] for i in reversed(range(10000))]
    assert Solution().merge(intervals) == [[0,10000]]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
