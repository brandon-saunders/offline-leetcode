from copy import deepcopy
import random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("times,n,k,expected", [
    param([[2,1,1],[2,3,1],[3,4,1]], 4, 2, 2, id="example-1"),
    param([[1,2,1]], 2, 1, 1, id="example-2"),
    param([[1,2,1]], 2, 2, -1, id="example-3"),
    param([[1,2,8],[1,3,1],[3,2,2]], 3, 1, 3, id="two-hops-beat-direct",
          marks=hint("1 -> 3 -> 2 costs 3, less than the direct edge of 8; BFS by hop count returns 8.")),
    param([[1,2,0],[2,1,0],[2,3,0]], 3, 1, 0, id="zero-weights",
          marks=hint("All edges cost 0, so every node hears the signal at time 0. Do not treat 0 as unvisited.")),
    param([[1,2,1]], 3, 1, -1, id="isolated-node",
          marks=hint("Node 3 has no edges at all, so it is never reached: -1.")),
    param([[1,2,10],[2,3,10],[1,3,30]], 3, 1, 20, id="longer-path-cheaper",
          marks=hint("Node 3 is reached at 20 through node 2, not 30 by the direct edge.")),
])
def test_examples_and_edges(times, n, k, expected):
    """Examples and edge cases: the three LeetCode examples plus a multi-hop path that beats a direct
    edge, zero-weight edges, and a node with no edges.

    - Edges are directed: add only u -> v to the adjacency list, not v -> u.
    - Nodes are labeled 1..n; size arrays n + 1 and take the max over distance[1:], not distance[0:].
    - Return -1 if any of the n nodes stays at infinity, including nodes that never appear in times.
    - Use Dijkstra with a min-heap and skip stale entries; marking a node done when it is pushed (not popped) keeps a worse distance.
    """
    assert Solution().networkDelayTime(deepcopy(times), n, k) == expected


def test_random_against_all_pairs_distances():
    """Brute-force check: 90 random directed graphs of 2-7 nodes with weights 0-20, compared against
    Floyd-Warshall shortest paths from a random source. The Message line shows (times, n, k).

    - The answer is the largest shortest-path distance from k, or -1 if any node is unreachable.
    - Zero-weight edges are common here; a node whose distance is 0 is still reached.
    - Relax an edge only when the new distance is strictly smaller, and keep going after the first visit to a node.
    """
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
        assert Solution().networkDelayTime(deepcopy(times), n, start + 1) == expected, repr((times, n, start + 1))


def test_long_directed_chain():
    """Edge case: a directed chain 1 -> 2 -> ... -> 100 with every edge costing 100, starting at 1;
    the last node hears the signal at 9900.

    - Return the max distance (the arrival time at node 100), not the sum of all distances.
    - Size the distance array for n = 100 nodes labeled 1..100; an array of size n misses node 100.
    - An "infinity" sentinel smaller than 9900 (such as 1000) makes the far end look unreachable.
    """
    times = [[u, u + 1, 100] for u in range(1, 100)]
    assert Solution().networkDelayTime(times, 100, 1) == 9900


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
