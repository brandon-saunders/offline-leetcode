from copy import deepcopy
import random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("points,expected", [
    param([[0,0],[2,2],[3,10],[5,2],[7,0]], 20, id="example-1"),
    param([[3,12],[-2,5],[-4,1]], 18, id="example-2"),
    param([[1000000,-1000000]], 0, id="single-point", marks=hint("One point needs no edges, so the cost is 0.")),
    param([[-1000000,-1000000],[1000000,1000000]], 4000000, id="opposite-corners",
          marks=hint("Manhattan distance |dx| + |dy| = 2,000,000 + 2,000,000; an infinity sentinel below that breaks here.")),
    param([[0,0],[0,1],[1,0],[1,1]], 3, id="unit-square",
          marks=hint("Four sides of length 1; the tree uses three of them, never a diagonal of length 2.")),
    param([[0,0],[2,0],[3,0],[10,0]], 10, id="collinear-uneven-gaps",
          marks=hint("Points on a line connect to their neighbors: 2 + 1 + 7 = 10.")),
])
def test_examples_and_edges(points, expected):
    """Examples and edge cases: the two LeetCode examples plus one point, two far corners, a unit
    square, and points on a line.

    - Edge weight is the Manhattan distance |x1 - x2| + |y1 - y2|, not Euclidean distance.
    - Every pair of points is a possible edge; this is a minimum spanning tree on the complete graph (Prim or Kruskal).
    - Add n - 1 edges in total; in Prim, skip points already in the tree when choosing the next one.
    """
    assert Solution().minCostConnectPoints(deepcopy(points)) == expected


def kruskal_oracle(points):
    edges = []
    for u,(x,y) in enumerate(points):
        for v in range(u):
            vx,vy = points[v]
            edges.append((abs(x-vx)+abs(y-vy),u,v))
    # Small-input component labels avoid sharing the reference's Prim state.
    component = list(range(len(points)))
    total = 0
    for weight,u,v in sorted(edges):
        a,b = component[u],component[v]
        if a != b:
            total += weight
            component = [a if c == b else c for c in component]
    return total


def test_small_point_sets():
    """Brute-force check: 100 random sets of 1-10 distinct points on a 13x13 grid, compared against
    Kruskal's algorithm on every pair. The Message line shows the points.

    - Equal distances are common on a small grid; a tie must not add an edge between points already connected.
    - Connecting each point to its nearest neighbor is not a spanning tree; it can leave separate clusters.
    - In Kruskal, union-find must merge the roots, not the points themselves.
    """
    rng = random.Random(1584)
    universe = [(x,y) for x in range(-6,7) for y in range(-6,7)]
    for _ in range(100):
        points = [list(p) for p in rng.sample(universe,rng.randint(1,10))]
        assert Solution().minCostConnectPoints(deepcopy(points)) == kruskal_oracle(points), repr(points)


def test_thousand_collinear_points():
    """Performance: 1000 points (the limit) on a line at x = 0..999; the tree costs 999.

    - Dense Prim with a min_dist array is O(n^2) and passes; a heap or sorting all 499,500 edges also works.
    - Prim that rescans every tree point against every outside point each round is O(n^3), about 10^9 here.
    """
    points = [[u,0] for u in range(1000)]
    assert Solution().minCostConnectPoints(points) == 999


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
