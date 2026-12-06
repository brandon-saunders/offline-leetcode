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


@pytest.mark.parametrize('intervals, new, expected', [
    param([[1,3],[6,9]], [2,5], [[1,5],[6,9]], id="example-1"),
    param([[1,2],[3,5],[6,7],[8,10],[12,16]], [4,8], [[1,2],[3,10],[12,16]], id="example-2"),
    param([], [0,0], [[0,0]], id="empty-list"),
    param([[2,4]], [0,1], [[0,1],[2,4]], id="insert-before"),
    param([[2,4]], [5,6], [[2,4],[5,6]], id="insert-after"),
    param([[1,10]], [3,3], [[1,10]], id="inside-existing"),
    param([[0,1],[3,4],[6,7]], [1,6], [[0,7]], id="touch-both-ends"),
    param([[0,1],[3,4]], [0,100000], [[0,100000]], id="covers-all"),
    param([[0,0],[2,2]], [1,1], [[0,0],[1,1],[2,2]], id="fits-in-gap"),
])
def test_cases(intervals, new, expected):
    """Examples and edge cases: the two LeetCode examples plus an empty list, inserting before, after,
    and inside, touching at both ends, covering everything, and fitting in a gap."""
    check(lambda: Solution().insert([x[:] for x in intervals], new[:]), expected,
          inputs={"intervals": intervals, "newInterval": new})


def test_every_small_insertion():
    """Brute-force check: inserting every [start, end] with 0 <= start <= end <= 10 into
    [[0,1],[3,4],[7,9]], checking the result is sorted, disjoint, and covers the same points."""
    intervals = [[0,1],[3,4],[7,9]]
    for start in range(11):
        for end in range(start,11):
            wanted = {t for t in range(21) if any(2*a <= t <= 2*b for a,b in intervals + [[start,end]])}

            def valid(actual):
                assert all(a <= b for a,b in actual), "each interval must have start <= end"
                assert all(a[1] < b[0] for a,b in zip(actual, actual[1:])), \
                    "the result must be sorted by start with no overlapping or touching intervals"
                for t in range(21):
                    assert any(2*a <= t <= 2*b for a,b in actual) == (t in wanted), \
                        f"point {t / 2:g} is {'missing from' if t in wanted else 'wrongly covered by'} the result"
                return True

            new = [start, end]
            check(lambda: Solution().insert([x[:] for x in intervals], new[:]), merged_from_samples(wanted, 20),
                  inputs={"intervals": intervals, "newInterval": new}, valid=valid)


def test_large_middle_bridge():
    """Performance: 10,000 intervals [3i, 3i+1] and a new interval [1, 29997] that bridges all of them; the
    result is [[0, 29998]]."""
    intervals = [[3*i,3*i+1] for i in range(10000)]
    check(lambda: Solution().insert(intervals, [1,29997]), [[0,29998]],
          inputs={"intervals": intervals, "newInterval": [1,29997]})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
