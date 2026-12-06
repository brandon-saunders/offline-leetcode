from copy import deepcopy
import random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_cost(points, expected):
    check(lambda: Solution().minCostConnectPoints(deepcopy(points)), expected, inputs={"points": points})


@pytest.mark.parametrize("points,expected", [
    param([[0,0],[2,2],[3,10],[5,2],[7,0]], 20, id="example-1"),
    param([[3,12],[-2,5],[-4,1]], 18, id="example-2"),
    param([[1000000,-1000000]], 0, id="single-point"),
    param([[-1000000,-1000000],[1000000,1000000]], 4000000, id="opposite-corners"),
    param([[0,0],[0,1],[1,0],[1,1]], 3, id="unit-square"),
    param([[0,0],[2,0],[3,0],[10,0]], 10, id="collinear-uneven-gaps"),
])
def test_examples_and_edges(points, expected):
    """Examples and edge cases: the two LeetCode examples plus one point, two far corners, a unit
    square, and points on a line."""
    check_cost(points, expected)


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
    Kruskal's algorithm on every pair."""
    rng = random.Random(1584)
    universe = [(x,y) for x in range(-6,7) for y in range(-6,7)]
    for _ in range(100):
        points = [list(p) for p in rng.sample(universe,rng.randint(1,10))]
        check_cost(points, kruskal_oracle(points))


def test_thousand_collinear_points():
    """Performance: 1000 points (the limit) on a line at x = 0..999; the tree costs 999."""
    points = [[u,0] for u in range(1000)]
    check(lambda: Solution().minCostConnectPoints(points), 999, inputs={"points": deepcopy(points)})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
