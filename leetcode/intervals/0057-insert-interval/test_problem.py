import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize('intervals, new, expected', [
    param([[1,3],[6,9]], [2,5], [[1,5],[6,9]], id="example-1"),
    param([[1,2],[3,5],[6,7],[8,10],[12,16]], [4,8], [[1,2],[3,10],[12,16]], id="example-2"),
    param([], [0,0], [[0,0]], id="empty-list", marks=hint("No existing intervals, so the result is just the new one.")),
    param([[2,4]], [0,1], [[0,1],[2,4]], id="insert-before", marks=hint("The new interval ends before 2, so it goes first and nothing merges.")),
    param([[2,4]], [5,6], [[2,4],[5,6]], id="insert-after", marks=hint("The new interval starts after 4, so it is appended at the end.")),
    param([[1,10]], [3,3], [[1,10]], id="inside-existing", marks=hint("The new interval lies inside [1,10], so the list is unchanged.")),
    param([[0,1],[3,4],[6,7]], [1,6], [[0,7]], id="touch-both-ends", marks=hint("[1,6] touches [0,1] at 1 and [6,7] at 6, so all three merge.")),
    param([[0,1],[3,4]], [0,100000], [[0,100000]], id="covers-all", marks=hint("The new interval swallows every existing one.")),
    param([[0,0],[2,2]], [1,1], [[0,0],[1,1],[2,2]], id="fits-in-gap", marks=hint("[1,1] shares no point with 0 or 2, so it sits between them.")),
])
def test_cases(intervals, new, expected):
    """Examples and edge cases: the two LeetCode examples plus an empty list, inserting before, after,
    and inside, touching at both ends, covering everything, and fitting in a gap.

    - Three phases: copy intervals that end before new starts (end < new start), merge every interval with start <= new end, then copy the rest.
    - Touching counts as overlap: an interval that starts exactly at new end must merge. Use start <= new end, not <, or touch-both-ends stays split.
    - Append the merged interval even when the input list is empty or every interval comes before it.
    """
    assert Solution().insert([x[:] for x in intervals], new[:]) == expected


def test_every_small_insertion():
    """Brute-force check: inserting every [start, end] with 0 <= start <= end <= 10 into
    [[0,1],[3,4],[7,9]], checking the result is sorted, disjoint, and covers the same points. The failure
    line shows the inserted interval.

    - Sharing one endpoint is overlap: [0,0] or [1,3] must merge with [0,1]. Check <= versus < in both comparisons.
    - New intervals that land in a gap, like [2,2] or [5,6], must not merge with their neighbors.
    - The result must stay sorted by start; insert the merged interval at its place, not at the end.
    - Merge with every overlapped interval, not only the first one.
    """
    intervals = [[0,1],[3,4],[7,9]]
    for start in range(11):
        for end in range(start,11):
            actual = Solution().insert([x[:] for x in intervals], [start,end])
            assert all(a <= b for a,b in actual), repr([start, end])
            assert all(a[1] < b[0] for a,b in zip(actual, actual[1:])), repr([start, end])
            for t in range(21):
                expected = any(2*a <= t <= 2*b for a,b in intervals + [[start,end]])
                assert any(2*a <= t <= 2*b for a,b in actual) == expected, repr([start, end])


def test_large_middle_bridge():
    """Performance: 10,000 intervals [3i, 3i+1] and a new interval [1, 29997] that bridges all of them; the
    result is [[0, 29998]].

    - One linear pass is O(n). Calling list.pop or list.insert in the middle for each merged interval is O(n^2).
    - The new interval ends at 29997, exactly where the last interval starts. That touch must merge (start <= new end).
    - The merged start is min(0, 1) = 0 and the end is max(29997, 29998) = 29998. Take the min and max, not the new interval's bounds.
    """
    intervals = [[3*i,3*i+1] for i in range(10000)]
    assert Solution().insert(intervals, [1,29997]) == [[0,29998]]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
