from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_cells(heights, expected):
    expected_set = set(expected)

    def valid(result):
        assert isinstance(result, list), f"the answer must be a list, not {type(result).__name__}"
        assert all(isinstance(cell, list) and len(cell) == 2 for cell in result), \
            "each coordinate must be a list [r, c]"
        coordinates = [tuple(cell) for cell in result]
        assert len(coordinates) == len(set(coordinates)), "a coordinate appears more than once"
        missing = sorted(expected_set - set(coordinates))
        extra = sorted(set(coordinates) - expected_set)
        assert not missing and not extra, f"missing cells {missing}, extra cells {extra}"
        return True

    check(lambda: Solution().pacificAtlantic([row[:] for row in heights]),
          [list(cell) for cell in sorted(expected_set)], inputs={"heights": heights}, valid=valid,
          note="any order")


@pytest.mark.parametrize("heights,expected", [
    param([[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]],
          [(0, 4), (1, 3), (1, 4), (2, 2), (3, 0), (3, 1), (4, 0)], id="example-1"),
    param([[1]], [(0, 0)], id="example-2"),
    param([[1, 2], [4, 3]], [(0, 1), (1, 0), (1, 1)], id="low-pacific-corner"),
    param([[0, 100000], [100000, 0]], [(0, 1), (1, 0)], id="two-pits"),
    param([[3, 1, 4, 2]], [(0, 0), (0, 1), (0, 2), (0, 3)], id="one-row"),
    param([[4], [0], [5]], [(0, 0), (1, 0), (2, 0)], id="one-column"),
])
def test_examples_and_height_direction(heights, expected):
    """Examples and edge cases: the two LeetCode examples plus 2x2 grids where low corners reach only one
    ocean, and a single row and column where every cell reaches both. Order of the result does not matter."""
    check_cells(heights, expected)


def forward_flow_oracle(heights):
    # Search downhill from each cell, the opposite direction to the reference.
    rows, columns = len(heights), len(heights[0])
    answer = set()
    for r in range(rows):
        for c in range(columns):
            reached = {(r, c)}
            stack = [(r, c)]
            while stack:
                row, column = stack.pop()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = row + dr, column + dc
                    if (0 <= nr < rows and 0 <= nc < columns and (nr, nc) not in reached
                            and heights[nr][nc] <= heights[row][column]):
                        reached.add((nr, nc))
                        stack.append((nr, nc))
            pacific = any(row == 0 or column == 0 for row, column in reached)
            atlantic = any(row == rows - 1 or column == columns - 1 for row, column in reached)
            if pacific and atlantic:
                answer.add((r, c))
    return answer


def test_all_small_terrains():
    """Brute-force check: all 729 2x3 grids with heights 0-2, compared against a downhill search from every
    cell that checks which ocean edges it reaches."""
    for cells in product(range(3), repeat=6):
        heights = [list(cells[:3]), list(cells[3:])]
        check_cells(heights, forward_flow_oracle(heights))


def test_seeded_terrains():
    """Brute-force check: 80 random 4x4 grids with heights 0-5, compared against a downhill search from every
    cell."""
    rng = Random(417)
    for _ in range(80):
        heights = [[rng.randrange(6) for _ in range(4)] for _ in range(4)]
        check_cells(heights, forward_flow_oracle(heights))


def test_maximum_plateau():
    """Performance: a 200x200 grid of equal heights; water spreads everywhere, so all 40,000 cells are in the
    answer."""
    heights = [[100000] * 200 for _ in range(200)]
    check_cells(heights, {(r, c) for r in range(200) for c in range(200)})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
