import pytest
from itertools import product
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize('grid,expected', [
    param([[2,1,1],[1,1,0],[0,1,1]], 4, id="example-1"),
    param([[2,1,1],[0,1,1],[1,0,1]], -1, id="example-2"),
    param([[0,2]], 0, id="example-3"),
    param([[0]], 0, id="single-empty", marks=hint("No fresh oranges at all, so 0 minutes are needed.")),
    param([[1]], -1, id="single-fresh", marks=hint("A fresh orange with no rotten source never rots, so the answer is -1.")),
    param([[2]], 0, id="single-rotten", marks=hint("Nothing fresh to rot, so the answer is 0 even though a rotten orange exists.")),
    param([[2,0],[0,1]], -1, id="diagonal-only", marks=hint("Rot spreads only up, down, left, right. A diagonal neighbor is never reached.")),
    param([[2,1,1,1,2]], 2, id="two-sources", marks=hint("Both rotten ends spread at the same time and meet in the middle after 2 minutes, not 4.")),
    param([[1,1],[1,1]], -1, id="no-rotten", marks=hint("All fresh with no rotten start: the answer is -1, not 0.")),
    param([[2,1,1,1,1,1,1,1,1,1]], 9, id="long-row", marks=hint("One source at the end of a row of 10 takes 9 minutes.")),
    param([[2]+[1]*9]+[[1]*10 for _ in range(9)], 18, id="full-10x10", marks=hint("One corner source on a 10x10 grid reaches the far corner after 9 + 9 = 18 minutes.")),
])
def test_examples_and_edges(grid, expected):
    """Examples and edge cases: the three LeetCode examples plus single cells, no rotten start,
    a diagonal-only gap, two sources in one row, and a corner source on a 10x10 grid.

    - Seed the queue with every rotten orange before the BFS starts. Starting from only the first one gives too large a time when there are several sources.
    - Count one minute per BFS layer (process len(queue) cells, then add 1). Adding 1 per popped cell, or once more after the last layer, gives the wrong time.
    - Return 0 when there are no fresh oranges and -1 when some fresh orange is never reached. Count fresh oranges up front and check the count at the end.
    """
    assert Solution().orangesRotting([r[:] for r in grid]) == expected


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
    simulation that rots all fresh neighbors of rotten oranges at once. The Message line shows the grid.

    - Oranges rotted during a minute must not spread again in that same minute. Mark them and push them for the next layer only.
    - Check the bounds on all four neighbors; a 2x3 grid hits every edge and corner case.
    - A grid of only 0s and 2s needs 0 minutes, and any isolated 1 makes the answer -1.
    """
    for values in product(range(3), repeat=6):
        grid = [list(values[:3]), list(values[3:])]
        expected = synchronous_oracle(grid)
        assert Solution().orangesRotting(grid) == expected, repr((values[:3], values[3:]))


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
