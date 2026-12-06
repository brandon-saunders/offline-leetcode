import pytest
from itertools import product
from pytest import param

from problem import Solution
from testinfo import check

EXAMPLE = [[0,0,1,0,0,0,0,1,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,1,1,0,1,0,0,0,0,0,0,0,0],[0,1,0,0,1,1,0,0,1,0,1,0,0],[0,1,0,0,1,1,0,0,1,1,1,0,0],[0,0,0,0,0,0,0,0,0,0,1,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,0,0,0,0,0,0,1,1,0,0,0,0]]

@pytest.mark.parametrize('grid, expected', [
    param(EXAMPLE, 6, id="example-1"),
    param([[0]*8], 0, id="example-2"),
    param([[0]], 0, id="single-water"),
    param([[1]], 1, id="single-land"),
    param([[1,0],[0,1]], 1, id="diagonal-pair"),
    param([[1,1],[1,1]], 4, id="full-square"),
    param([[1,0,1,1,1,0,1]], 3, id="one-row"),
    param([[1],[1],[0],[1]], 2, id="one-column"),
    param([[1,1,0],[0,1,0],[1,0,1]], 3, id="bent-island-with-corner-neighbors"),
    param([[1]*50 for _ in range(50)], 2500, id="all-land-50x50"),
])
def test_examples_and_boundaries(grid, expected):
    """Examples and edge cases: the two LeetCode examples plus single cells, corner-only contact, a single row
    and column, an L shape, and a 50x50 grid of all land."""
    check(lambda: Solution().maxAreaOfIsland([r[:] for r in grid]), expected, inputs={"grid": grid})


def component_oracle(grid):
    # Repeated set closure, deliberately independent of a stack traversal.
    land = {(r,c) for r,row in enumerate(grid) for c,x in enumerate(row) if x}
    best = 0
    while land:
        component = {min(land)}
        while True:
            expanded = component | {p for p in land if any(
                abs(p[0]-q[0]) + abs(p[1]-q[1]) == 1 for q in component)}
            if expanded == component:
                break
            component = expanded
        best = max(best, len(component))
        land -= component
    return best


def test_all_two_by_three_grids():
    """Brute-force check: all 64 grids of size 2x3, compared against growing each island by repeated set
    closure."""
    for bits in product((0,1), repeat=6):
        grid = [list(bits[:3]), list(bits[3:])]
        expected = component_oracle(grid)
        check(lambda: Solution().maxAreaOfIsland(grid), expected, inputs={"grid": grid})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
