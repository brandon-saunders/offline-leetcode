from copy import deepcopy
import random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_delay(times, n, k, expected):
    check(lambda: Solution().networkDelayTime(deepcopy(times), n, k), expected,
          inputs={"times": times, "n": n, "k": k})


@pytest.mark.parametrize("times,n,k,expected", [
    param([[2,1,1],[2,3,1],[3,4,1]], 4, 2, 2, id="example-1"),
    param([[1,2,1]], 2, 1, 1, id="example-2"),
    param([[1,2,1]], 2, 2, -1, id="example-3"),
    param([[1,2,8],[1,3,1],[3,2,2]], 3, 1, 3, id="two-hops-beat-direct"),
    param([[1,2,0],[2,1,0],[2,3,0]], 3, 1, 0, id="zero-weights"),
    param([[1,2,1]], 3, 1, -1, id="isolated-node"),
    param([[1,2,10],[2,3,10],[1,3,30]], 3, 1, 20, id="longer-path-cheaper"),
])
def test_examples_and_edges(times, n, k, expected):
    """Examples and edge cases: the three LeetCode examples plus a multi-hop path that beats a direct
    edge, zero-weight edges, and a node with no edges."""
    check_delay(times, n, k, expected)


def test_random_against_all_pairs_distances():
    """Brute-force check: 90 random directed graphs of 2-7 nodes with weights 0-20, compared against
    Floyd-Warshall shortest paths from a random source."""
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
        check_delay(times, n, start + 1, expected)


def test_long_directed_chain():
    """Edge case: a directed chain 1 -> 2 -> ... -> 100 with every edge costing 100, starting at 1;
    the last node hears the signal at 9900."""
    times = [[u, u + 1, 100] for u in range(1, 100)]
    check_delay(times, 100, 1, 9900)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
