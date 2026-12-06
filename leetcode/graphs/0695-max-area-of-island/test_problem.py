import pytest
from itertools import product
from pytest import param

from problem import Solution

hint = pytest.mark.hint

EXAMPLE = [[0,0,1,0,0,0,0,1,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,1,1,0,1,0,0,0,0,0,0,0,0],[0,1,0,0,1,1,0,0,1,0,1,0,0],[0,1,0,0,1,1,0,0,1,1,1,0,0],[0,0,0,0,0,0,0,0,0,0,1,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,0,0,0,0,0,0,1,1,0,0,0,0]]

@pytest.mark.parametrize('grid, expected', [
    param(EXAMPLE, 6, id="example-1"),
    param([[0]*8], 0, id="example-2"),
    param([[0]], 0, id="single-water", marks=hint("No land at all, so the largest area is 0.")),
    param([[1]], 1, id="single-land", marks=hint("One land cell is an island of area 1.")),
    param([[1,0],[0,1]], 1, id="diagonal-pair",
          marks=hint("Cells that touch only at a corner are separate islands of area 1, not one island of 2.")),
    param([[1,1],[1,1]], 4, id="full-square", marks=hint("All four cells form one island of area 4.")),
    param([[1,0,1,1,1,0,1]], 3, id="one-row", marks=hint("Islands of size 1, 3, and 1 in one row; the answer is the largest, 3.")),
    param([[1],[1],[0],[1]], 2, id="one-column", marks=hint("Islands of size 2 and 1 in one column.")),
    param([[1,1,0],[0,1,0],[1,0,1]], 3, id="bent-island-with-corner-neighbors",
          marks=hint("An L-shaped island of 3 plus two single cells that touch it only at corners.")),
    param([[1]*50 for _ in range(50)], 2500, id="all-land-50x50",
          marks=hint("One island of 2,500 cells; each cell must be counted once.")),
])
def test_examples_and_boundaries(grid, expected):
    """Examples and edge cases: the two LeetCode examples plus single cells, corner-only contact, a single row
    and column, an L shape, and a 50x50 grid of all land.

    - Count only up, down, left, right neighbors. Including diagonals merges separate islands and gives too large an area.
    - Mark a cell visited before counting it (or when pushing it). Marking on pop lets a cell be counted more than once.
    - Track the maximum over all islands, and return 0 when there is no land.
    """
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
    """Brute-force check: all 64 grids of size 2x3, compared against growing each island by repeated set
    closure. The Message line shows the input grid.

    - An area that is too small usually means the flood fill skips a direction, often up or left, so part of an island is counted as another.
    - An area that is too large usually means diagonal neighbors were included or a cell was counted twice.
    """
    for bits in product((0,1), repeat=6):
        grid = [list(bits[:3]), list(bits[3:])]
        expected = component_oracle(grid)
        assert Solution().maxAreaOfIsland(grid) == expected, repr([list(bits[:3]), list(bits[3:])])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
