import pytest

from problem import Solution


@pytest.mark.parametrize('intervals, new, expected', [
    ([[1,3],[6,9]], [2,5], [[1,5],[6,9]]),
    ([[1,2],[3,5],[6,7],[8,10],[12,16]], [4,8], [[1,2],[3,10],[12,16]]),
    ([], [0,0], [[0,0]]),
    ([[2,4]], [0,1], [[0,1],[2,4]]),
    ([[2,4]], [5,6], [[2,4],[5,6]]),
    ([[1,10]], [3,3], [[1,10]]),
    ([[0,1],[3,4],[6,7]], [1,6], [[0,7]]),
    ([[0,1],[3,4]], [0,100000], [[0,100000]]),
    ([[0,0],[2,2]], [1,1], [[0,0],[1,1],[2,2]]),
])
def test_cases(intervals, new, expected):
    assert Solution().insert([x[:] for x in intervals], new[:]) == expected


def test_every_small_insertion():
    intervals = [[0,1],[3,4],[7,9]]
    for start in range(11):
        for end in range(start,11):
            actual = Solution().insert([x[:] for x in intervals], [start,end])
            assert all(a <= b for a,b in actual)
            assert all(a[1] < b[0] for a,b in zip(actual, actual[1:]))
            for t in range(21):
                expected = any(2*a <= t <= 2*b for a,b in intervals + [[start,end]])
                assert any(2*a <= t <= 2*b for a,b in actual) == expected


def test_large_middle_bridge():
    intervals = [[3*i,3*i+1] for i in range(10000)]
    assert Solution().insert(intervals, [1,29997]) == [[0,29998]]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
