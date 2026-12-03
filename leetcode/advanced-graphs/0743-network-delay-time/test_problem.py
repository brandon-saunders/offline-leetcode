from copy import deepcopy
import random

import pytest

from problem import Solution


@pytest.mark.parametrize("times,n,k,expected", [
    ([[2,1,1],[2,3,1],[3,4,1]], 4, 2, 2),
    ([[1,2,1]], 2, 1, 1),
    ([[1,2,1]], 2, 2, -1),
    ([[1,2,8],[1,3,1],[3,2,2]], 3, 1, 3),
    ([[1,2,0],[2,1,0],[2,3,0]], 3, 1, 0),
    ([[1,2,1]], 3, 1, -1),
    ([[1,2,10],[2,3,10],[1,3,30]], 3, 1, 20),
])
def test_examples_and_edges(times, n, k, expected):
    assert Solution().networkDelayTime(deepcopy(times), n, k) == expected


def test_random_against_all_pairs_distances():
    rng = random.Random(743)
    for _ in range(90):
        n = rng.randint(2, 7)
        times = [[u + 1, v + 1, rng.randint(0, 20)]
                 for u in range(n) for v in range(n) if u != v and rng.random() < 0.35]
        if not times:
            times = [[1, 2, 0]]
        d = [[float("inf")] * n for _ in range(n)]
        for u in range(n):
            d[u][u] = 0
        for u, v, w in times:
            d[u - 1][v - 1] = w
        for middle in range(n):
            for u in range(n):
                for v in range(n):
                    d[u][v] = min(d[u][v], d[u][middle] + d[middle][v])
        start = rng.randrange(n)
        expected = max(d[start])
        if expected == float("inf"):
            expected = -1
        assert Solution().networkDelayTime(deepcopy(times), n, start + 1) == expected


def test_long_directed_chain():
    times = [[u, u + 1, 100] for u in range(1, 100)]
    assert Solution().networkDelayTime(times, 100, 1) == 9900


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
