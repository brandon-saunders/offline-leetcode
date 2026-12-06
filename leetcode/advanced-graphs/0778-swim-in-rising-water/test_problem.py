from copy import deepcopy
import random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_swim(grid, expected):
    check(lambda: Solution().swimInWater(deepcopy(grid)), expected, inputs={"grid": grid})


@pytest.mark.parametrize("grid,expected", [
    param([[0,2],[1,3]], 3, id="example-1"),
    param([[0,1,2,3,4],[24,23,22,21,5],[12,13,14,15,16],[11,17,18,19,20],[10,9,8,7,6]], 16, id="example-2"),
    param([[0]], 0, id="single-cell"),
    param([[3,2],[0,1]], 3, id="start-is-highest"),
    param([[0,7,8],[1,6,5],[2,3,4]], 4, id="path-around-the-edge"),
])
def test_examples_and_edges(grid, expected):
    """Examples and edge cases: the two LeetCode examples, a 1x1 grid, a start cell higher than the
    rest, and a path that has to go the long way around."""
    check_swim(grid, expected)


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
    against flood-filling from (0, 0) at each water level until the goal is reached."""
    rng = random.Random(778)
    for _ in range(85):
        n = rng.randint(1, 5)
        cells = list(range(n*n))
        rng.shuffle(cells)
        grid = [cells[r*n:(r+1)*n] for r in range(n)]
        check_swim(grid, threshold_oracle(grid))


def test_maximum_grid():
    """Performance: a 50x50 grid numbered 0..2499 in row-major order; the goal cell is 2499, so that is
    the answer."""
    grid = [[r * 50 + c for c in range(50)] for r in range(50)]
    check(lambda: Solution().swimInWater(grid), 2499, inputs={"grid": grid})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
