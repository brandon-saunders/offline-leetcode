import pytest
from itertools import product
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize('grid,expected', [
    param([[2,1,1],[1,1,0],[0,1,1]], 4, id="example-1"),
    param([[2,1,1],[0,1,1],[1,0,1]], -1, id="example-2"),
    param([[0,2]], 0, id="example-3"),
    param([[0]], 0, id="single-empty"),
    param([[1]], -1, id="single-fresh"),
    param([[2]], 0, id="single-rotten"),
    param([[2,0],[0,1]], -1, id="diagonal-only"),
    param([[2,1,1,1,2]], 2, id="two-sources"),
    param([[1,1],[1,1]], -1, id="no-rotten"),
    param([[2,1,1,1,1,1,1,1,1,1]], 9, id="long-row"),
    param([[2]+[1]*9]+[[1]*10 for _ in range(9)], 18, id="full-10x10"),
])
def test_examples_and_edges(grid, expected):
    """Examples and edge cases: the three LeetCode examples plus single cells, no rotten start,
    a diagonal-only gap, two sources in one row, and a corner source on a 10x10 grid."""
    check(lambda: Solution().orangesRotting([r[:] for r in grid]), expected, inputs={"grid": grid})


def synchronous_oracle(grid):
    state = [r[:] for r in grid]
    time = 0
    while any(1 in row for row in state):
        updates = []
        for r,row in enumerate(state):
            for c,value in enumerate(row):
                if value == 1 and any(0 <= nr < len(state) and 0 <= nc < len(row)
                                      and state[nr][nc] == 2
                                      for nr,nc in ((r-1,c),(r+1,c),(r,c-1),(r,c+1))):
                    updates.append((r,c))
        if not updates:
            return -1
        for r,c in updates:
            state[r][c] = 2
        time += 1
    return time


def test_exhaustive_small_grids():
    """Brute-force check: every 2x3 grid with cells 0, 1, or 2, compared against a minute-by-minute
    simulation that rots all fresh neighbors of rotten oranges at once."""
    for values in product(range(3), repeat=6):
        grid = [list(values[:3]), list(values[3:])]
        expected = synchronous_oracle(grid)
        check(lambda: Solution().orangesRotting(grid), expected, inputs={"grid": grid})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
