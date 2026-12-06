from copy import deepcopy
import random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("grid,expected", [
    param([[0,2],[1,3]], 3, id="example-1"),
    param([[0,1,2,3,4],[24,23,22,21,5],[12,13,14,15,16],[11,17,18,19,20],[10,9,8,7,6]], 16, id="example-2"),
    param([[0]], 0, id="single-cell", marks=hint("Start and goal are the same cell, so the answer is its elevation, 0.")),
    param([[3,2],[0,1]], 3, id="start-is-highest",
          marks=hint("The start cell has elevation 3, so no path can finish before time 3. Seed the search with grid[0][0], not 0.")),
    param([[0,7,8],[1,6,5],[2,3,4]], 4, id="path-around-the-edge",
          marks=hint("The best path runs down the left column and along the bottom row (0, 1, 2, 3, 4), avoiding the middle.")),
])
def test_examples_and_edges(grid, expected):
    """Examples and edge cases: the two LeetCode examples, a 1x1 grid, a start cell higher than the
    rest, and a path that has to go the long way around.

    - The cost of a path is the max elevation on it, including the start and goal cells; it is not a sum.
    - In Dijkstra, the new cost for a neighbor is max(current time, grid[nr][nc]); start the heap at (grid[0][0], 0, 0).
    - Only 4-directional moves are allowed; diagonals give answers that are too small.
    """
    assert Solution().swimInWater(deepcopy(grid)) == expected


def threshold_oracle(grid):
    n = len(grid)
    for level in range(n * n):
        if grid[0][0] > level:
            continue
        seen = {(0, 0)}
        pending = [(0, 0)]
        while pending:
            r, c = pending.pop()
            for nr, nc in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
                if (0 <= nr < n and 0 <= nc < n and (nr,nc) not in seen
                        and grid[nr][nc] <= level):
                    seen.add((nr,nc))
                    pending.append((nr,nc))
        if (n-1,n-1) in seen:
            return level
    raise AssertionError("No threshold connected the grid")


def test_permuted_grids():
    """Brute-force check: 85 random n x n grids (n = 1-5) holding a shuffle of 0..n*n - 1, compared
    against flood-filling from (0, 0) at each water level until the goal is reached.
    The Message line shows the grid.

    - Return when the goal is popped from the heap, not when it is first pushed; an early push can carry a higher level.
    - Keep a best-level grid or a visited set so cells are not expanded forever.
    - A greedy walk that always steps to the lowest neighbor can get stuck in a dead end.
    """
    rng = random.Random(778)
    for _ in range(85):
        n = rng.randint(1, 5)
        cells = list(range(n*n))
        rng.shuffle(cells)
        grid = [cells[r*n:(r+1)*n] for r in range(n)]
        assert Solution().swimInWater(deepcopy(grid)) == threshold_oracle(grid), repr(grid)


def test_maximum_grid():
    """Performance: a 50x50 grid numbered 0..2499 in row-major order; the goal cell is 2499, so that is
    the answer.

    - Dijkstra with a heap or binary search over levels with a BFS is O(n^2 log n) and passes; a fresh flood fill for every level from 0 to 2499 is O(n^4).
    - The goal's own elevation counts toward the answer.
    """
    grid = [[r * 50 + c for c in range(50)] for r in range(50)]
    assert Solution().swimInWater(grid) == 2499


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
