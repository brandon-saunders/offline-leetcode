import random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def merged_from_samples(points, limit):
    """Merged intervals rebuilt from the covered half-step samples 0..limit (t stands for t / 2)."""
    result = []
    for t in range(limit + 1):
        if t in points and (t - 1) not in points:
            start = t
        if t in points and (t + 1) not in points:
            result.append([start // 2, t // 2])
    return result


@pytest.mark.parametrize('intervals, expected', [
    param([[1,3],[2,6],[8,10],[15,18]], [[1,6],[8,10],[15,18]], id="example-1"),
    param([[1,4],[4,5]], [[1,5]], id="example-2"),
    param([[4,7],[1,4]], [[1,7]], id="example-3"),
    param([[0,0]], [[0,0]], id="single-point"),
    param([[1,10],[2,3],[4,5],[1,10]], [[1,10]], id="contained-and-duplicate"),
    param([[4,5],[0,1],[1,2],[2,4]], [[0,5]], id="unsorted-touching-chain"),
    param([[0,0],[2,2],[1,1]], [[0,0],[1,1],[2,2]], id="separate-points"),
])
def test_cases(intervals, expected):
    """Examples and edge cases: the three LeetCode examples plus a single point, contained and duplicate
    intervals, an unsorted touching chain, and separate points. The result is compared after sorting."""
    check(lambda: Solution().merge([x[:] for x in intervals]), expected, inputs={"intervals": intervals},
          valid=lambda actual: sorted(actual) == expected, note="any order")


def test_small_union_oracle():
    """Brute-force check: 120 seeded lists of 1-12 intervals in 0-8, checking that the result is sorted,
    disjoint, and covers exactly the same points (sampled at half steps) as the input."""
    rng = random.Random(56)
    for _ in range(120):
        intervals = [sorted(rng.choices(range(9), k=2)) for _ in range(rng.randint(1,12))]
        # Half-integer samples also detect mistakenly filling a gap between integers.
        wanted = {t for t in range(17) if any(2*a <= t <= 2*b for a,b in intervals)}

        def valid(result):
            actual = sorted(result)
            assert all(len(x) == 2 and x[0] <= x[1] for x in actual), "each interval must be [start, end] with start <= end"
            assert all(a[1] < b[0] for a, b in zip(actual, actual[1:])), "two intervals in the result overlap or touch"
            got = {t for t in range(17) if any(2*a <= t <= 2*b for a,b in actual)}
            assert got == wanted, "the result does not cover the same points as the input"
            return True

        check(lambda: Solution().merge([x[:] for x in intervals]), merged_from_samples(wanted, 16),
              inputs={"intervals": intervals}, valid=valid, note="any order")


def test_long_touching_chain():
    """Performance: 10,000 touching intervals [i, i+1] given in reverse order; the result is [[0, 10000]]."""
    intervals = [[i,i+1] for i in reversed(range(10000))]
    check(lambda: Solution().merge(intervals), [[0,10000]], inputs={"intervals": intervals})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
