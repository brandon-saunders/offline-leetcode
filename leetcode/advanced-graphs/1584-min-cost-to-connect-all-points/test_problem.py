from copy import deepcopy
import random

import pytest

from problem import Solution


@pytest.mark.parametrize("points,expected", [
    ([[0,0],[2,2],[3,10],[5,2],[7,0]], 20),
    ([[3,12],[-2,5],[-4,1]], 18),
    ([[1000000,-1000000]], 0),
    ([[-1000000,-1000000],[1000000,1000000]], 4000000),
    ([[0,0],[0,1],[1,0],[1,1]], 3),
    ([[0,0],[2,0],[3,0],[10,0]], 10),
])
def test_examples_and_edges(points, expected):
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
    rng = random.Random(1584)
    universe = [(x,y) for x in range(-6,7) for y in range(-6,7)]
    for _ in range(100):
        points = [list(p) for p in rng.sample(universe,rng.randint(1,10))]
        assert Solution().minCostConnectPoints(deepcopy(points)) == kruskal_oracle(points)


def test_thousand_collinear_points():
    points = [[u,0] for u in range(1000)]
    assert Solution().minCostConnectPoints(points) == 999


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
