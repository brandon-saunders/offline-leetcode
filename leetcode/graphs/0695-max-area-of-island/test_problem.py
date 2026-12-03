import pytest
from itertools import product

from problem import Solution

EXAMPLE = [[0,0,1,0,0,0,0,1,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,1,1,0,1,0,0,0,0,0,0,0,0],[0,1,0,0,1,1,0,0,1,0,1,0,0],[0,1,0,0,1,1,0,0,1,1,1,0,0],[0,0,0,0,0,0,0,0,0,0,1,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,0,0,0,0,0,0,1,1,0,0,0,0]]

@pytest.mark.parametrize('grid, expected', [
    (EXAMPLE, 6), ([[0]*8], 0), ([[0]], 0), ([[1]], 1),
    ([[1,0],[0,1]], 1), ([[1,1],[1,1]], 4),
    ([[1,0,1,1,1,0,1]], 3), ([[1],[1],[0],[1]], 2),
    ([[1,1,0],[0,1,0],[1,0,1]], 3),
    ([[1]*50 for _ in range(50)], 2500),
])
def test_examples_and_boundaries(grid, expected):
    assert Solution().maxAreaOfIsland([r[:] for r in grid]) == expected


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
    for bits in product((0,1), repeat=6):
        grid = [list(bits[:3]), list(bits[3:])]
        expected = component_oracle(grid)
        assert Solution().maxAreaOfIsland(grid) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
