import pytest
from itertools import product

from problem import Solution

@pytest.mark.parametrize('grid,expected', [
    ([[2,1,1],[1,1,0],[0,1,1]], 4),
    ([[2,1,1],[0,1,1],[1,0,1]], -1), ([[0,2]], 0),
    ([[0]], 0), ([[1]], -1), ([[2]], 0),
    ([[2,0],[0,1]], -1), ([[2,1,1,1,2]], 2),
    ([[1,1],[1,1]], -1), ([[2,1,1,1,1,1,1,1,1,1]], 9),
    ([[2]+[1]*9]+[[1]*10 for _ in range(9)], 18),
])
def test_examples_and_edges(grid, expected):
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
    for values in product(range(3), repeat=6):
        grid = [list(values[:3]), list(values[3:])]
        expected = synchronous_oracle(grid)
        assert Solution().orangesRotting(grid) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
