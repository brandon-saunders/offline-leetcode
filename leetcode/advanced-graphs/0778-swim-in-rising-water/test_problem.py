from copy import deepcopy
import random

import pytest

from problem import Solution


@pytest.mark.parametrize("grid,expected", [
    ([[0,2],[1,3]], 3),
    ([[0,1,2,3,4],[24,23,22,21,5],[12,13,14,15,16],[11,17,18,19,20],[10,9,8,7,6]], 16),
    ([[0]], 0),
    ([[3,2],[0,1]], 3),
    ([[0,7,8],[1,6,5],[2,3,4]], 4),
])
def test_examples_and_edges(grid, expected):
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
    rng = random.Random(778)
    for _ in range(85):
        n = rng.randint(1, 5)
        cells = list(range(n*n))
        rng.shuffle(cells)
        grid = [cells[r*n:(r+1)*n] for r in range(n)]
        assert Solution().swimInWater(deepcopy(grid)) == threshold_oracle(grid)


def test_maximum_grid():
    grid = [[r * 50 + c for c in range(50)] for r in range(50)]
    assert Solution().swimInWater(grid) == 2499


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
