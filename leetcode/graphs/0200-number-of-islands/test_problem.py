from itertools import product

import pytest

from problem import Solution


@pytest.mark.parametrize("rows,expected", [
    (["11110", "11010", "11000", "00000"], 1),
    (["11000", "11000", "00100", "00011"], 3),
    (["0"], 0),
    (["1"], 1),
    (["10101"], 3),
    (["1", "0", "1", "1"], 2),
    (["101", "010", "101"], 5),
    (["111", "101", "111"], 1),
    (["101", "111", "101"], 1),
])
def test_examples_and_shapes(rows, expected):
    assert Solution().numIslands([list(row) for row in rows]) == expected


def partition_oracle(grid):
    # Merge tiny sets for each adjacent pair of land cells.
    groups = [{(r, c)} for r, row in enumerate(grid) for c, value in enumerate(row) if value == "1"]
    for r, row in enumerate(grid):
        for c, value in enumerate(row):
            if value != "1":
                continue
            for nr, nc in ((r + 1, c), (r, c + 1)):
                if nr < len(grid) and nc < len(row) and grid[nr][nc] == "1":
                    first = next(group for group in groups if (r, c) in group)
                    second = next(group for group in groups if (nr, nc) in group)
                    if first is not second:
                        first.update(second)
                        groups.remove(second)
    return len(groups)


def test_all_three_by_three_maps():
    for cells in product("01", repeat=9):
        grid = [list(cells[r:r + 3]) for r in range(0, 9, 3)]
        expected = partition_oracle(grid)
        assert Solution().numIslands(grid) == expected


def test_maximum_solid_land():
    assert Solution().numIslands([["1"] * 300 for _ in range(300)]) == 1


def test_maximum_checkerboard():
    grid = [[str((r + c) % 2) for c in range(300)] for r in range(300)]
    assert Solution().numIslands(grid) == 45000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
