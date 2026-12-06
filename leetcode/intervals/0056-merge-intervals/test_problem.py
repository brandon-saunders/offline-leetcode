import random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize('intervals, expected', [
    param([[1,3],[2,6],[8,10],[15,18]], [[1,6],[8,10],[15,18]], id="example-1"),
    param([[1,4],[4,5]], [[1,5]], id="example-2"),
    param([[4,7],[1,4]], [[1,7]], id="example-3"),
    param([[0,0]], [[0,0]], id="single-point", marks=hint("One zero-length interval is returned as is.")),
    param([[1,10],[2,3],[4,5],[1,10]], [[1,10]], id="contained-and-duplicate", marks=hint("Intervals inside [1,10] must not shrink its end; use max(end, current end).")),
    param([[4,5],[0,1],[1,2],[2,4]], [[0,5]], id="unsorted-touching-chain", marks=hint("After sorting, each interval touches the next at one point, so all merge into [0,5].")),
    param([[0,0],[2,2],[1,1]], [[0,0],[1,1],[2,2]], id="separate-points", marks=hint("Points 0, 1, 2 do not share a point, so none merge.")),
])
def test_cases(intervals, expected):
    """Examples and edge cases: the three LeetCode examples plus a single point, contained and duplicate
    intervals, an unsorted touching chain, and separate points. The result is compared after sorting.

    - Sort by start first. The input is not sorted (example-3, unsorted-touching-chain).
    - Merge when start <= last end. Using < leaves touching intervals like [1,4] and [4,5] apart.
    - Set last end = max(last end, end). Assigning end directly shrinks [1,10] when [2,3] follows it.
    """
    actual = Solution().merge([x[:] for x in intervals])
    assert sorted(actual) == expected


def test_small_union_oracle():
    """Brute-force check: 120 seeded lists of 1-12 intervals in 0-8, checking that the result is sorted,
    disjoint, and covers exactly the same points (sampled at half steps) as the input. The Message line
    shows the input intervals.

    - Intervals like [2,3] and [4,5] share no point and must stay separate. Merge only when start <= last end, not start <= last end + 1.
    - Merged intervals must not overlap or touch each other in the result.
    - Do not drop zero-length intervals such as [3,3].
    """
    rng = random.Random(56)
    for _ in range(120):
        intervals = [sorted(rng.choices(range(9), k=2)) for _ in range(rng.randint(1,12))]
        actual = sorted(Solution().merge([x[:] for x in intervals]))
        assert all(len(x) == 2 and x[0] <= x[1] for x in actual), repr(intervals)
        assert all(a[1] < b[0] for a, b in zip(actual, actual[1:])), repr(intervals)
        # Half-integer samples also detect mistakenly filling a gap between integers.
        wanted = {t for t in range(17) if any(2*a <= t <= 2*b for a,b in intervals)}
        got = {t for t in range(17) if any(2*a <= t <= 2*b for a,b in actual)}
        assert got == wanted, repr(intervals)


def test_long_touching_chain():
    """Performance: 10,000 touching intervals [i, i+1] given in reverse order; the result is [[0, 10000]].

    - Sort once and merge in one pass: O(n log n). Repeatedly merging pairs until nothing changes is O(n^2).
    - The result is compared without sorting, so return it in start order.
    """
    intervals = [[i,i+1] for i in reversed(range(10000))]
    assert Solution().merge(intervals) == [[0,10000]]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
