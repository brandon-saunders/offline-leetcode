from itertools import product
from random import Random

import pytest

from problem import Solution


def check(heights, expected):
    result = Solution().pacificAtlantic([row[:] for row in heights])
    assert isinstance(result, list)
    assert all(isinstance(cell, list) and len(cell) == 2 for cell in result)
    coordinates = [tuple(cell) for cell in result]
    assert len(coordinates) == len(set(coordinates)), "Return each coordinate only once"
    assert set(coordinates) == set(expected)


@pytest.mark.parametrize("heights,expected", [
    ([[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]],
     [(0, 4), (1, 3), (1, 4), (2, 2), (3, 0), (3, 1), (4, 0)]),
    ([[1]], [(0, 0)]),
    ([[1, 2], [4, 3]], [(0, 1), (1, 0), (1, 1)]),
    ([[0, 100000], [100000, 0]], [(0, 1), (1, 0)]),
    ([[3, 1, 4, 2]], [(0, 0), (0, 1), (0, 2), (0, 3)]),
    ([[4], [0], [5]], [(0, 0), (1, 0), (2, 0)]),
])
def test_examples_and_height_direction(heights, expected):
    check(heights, expected)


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
    for cells in product(range(3), repeat=6):
        heights = [list(cells[:3]), list(cells[3:])]
        check(heights, forward_flow_oracle(heights))


def test_seeded_terrains():
    rng = Random(417)
    for _ in range(80):
        heights = [[rng.randrange(6) for _ in range(4)] for _ in range(4)]
        check(heights, forward_flow_oracle(heights))


def test_maximum_plateau():
    heights = [[100000] * 200 for _ in range(200)]
    check(heights, {(r, c) for r in range(200) for c in range(200)})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
