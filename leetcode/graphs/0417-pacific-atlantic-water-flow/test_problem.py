from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


def check(heights, expected):
    result = Solution().pacificAtlantic([row[:] for row in heights])
    assert isinstance(result, list)
    assert all(isinstance(cell, list) and len(cell) == 2 for cell in result)
    coordinates = [tuple(cell) for cell in result]
    assert len(coordinates) == len(set(coordinates)), "Return each coordinate only once"
    assert set(coordinates) == set(expected)


@pytest.mark.parametrize("heights,expected", [
    param([[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]],
          [(0, 4), (1, 3), (1, 4), (2, 2), (3, 0), (3, 1), (4, 0)], id="example-1"),
    param([[1]], [(0, 0)], id="example-2"),
    param([[1, 2], [4, 3]], [(0, 1), (1, 0), (1, 1)], id="low-pacific-corner",
          marks=hint("(0, 0) touches only the Pacific and is lower than both neighbors, so it cannot reach the Atlantic.")),
    param([[0, 100000], [100000, 0]], [(0, 1), (1, 0)], id="two-pits",
          marks=hint("The two high corners touch both oceans. Each 0 cell touches one ocean and is lower than its neighbors.")),
    param([[3, 1, 4, 2]], [(0, 0), (0, 1), (0, 2), (0, 3)], id="one-row",
          marks=hint("In a single row every cell borders the Pacific above and the Atlantic below, whatever its height.")),
    param([[4], [0], [5]], [(0, 0), (1, 0), (2, 0)], id="one-column",
          marks=hint("In a single column every cell borders the Pacific on the left and the Atlantic on the right.")),
])
def test_examples_and_height_direction(heights, expected):
    """Examples and edge cases: the two LeetCode examples plus 2x2 grids where low corners reach only one
    ocean, and a single row and column where every cell reaches both. Order of the result does not matter.

    - Search uphill from the ocean edges: step to a neighbor only if its height is >= the current cell's height. Flipping the comparison drops cells or adds wrong ones.
    - The Pacific edges are row 0 and column 0; the Atlantic edges are the last row and the last column. A 1-row grid touches both.
    - Return each [r, c] once, as a list of 2-element lists.
    """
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
    """Brute-force check: all 729 2x3 grids with heights 0-2, compared against a downhill search from every
    cell that checks which ocean edges it reaches.

    - Ties are common with heights 0-2. Water flows to a neighbor of equal height, so the uphill search must accept >=, not only >.
    - A cell is in the answer only if it is in both the Pacific set and the Atlantic set; take the intersection, not the union.
    """
    for cells in product(range(3), repeat=6):
        heights = [list(cells[:3]), list(cells[3:])]
        check(heights, forward_flow_oracle(heights))


def test_seeded_terrains():
    """Brute-force check: 80 random 4x4 grids with heights 0-5, compared against a downhill search from every
    cell.

    - Seed the Pacific search from all of row 0 and column 0, and the Atlantic search from all of the last row and last column. Missing one edge drops cells.
    - Mark cells visited per ocean. Sharing one visited set between the two searches stops the second search early.
    """
    rng = Random(417)
    for _ in range(80):
        heights = [[rng.randrange(6) for _ in range(4)] for _ in range(4)]
        check(heights, forward_flow_oracle(heights))


def test_maximum_plateau():
    """Performance: a 200x200 grid of equal heights; water spreads everywhere, so all 40,000 cells are in the
    answer.

    - Searching downhill from every cell separately is O((mn)^2), about 1.6 * 10^9 steps here. Run two searches inward from the ocean edges.
    - Equal heights must count as flowing (>=). With > only, just the edge cells come back.
    - Recursive DFS on 40,000 cells can hit the recursion limit; use an explicit stack or a deque.
    """
    heights = [[100000] * 200 for _ in range(200)]
    check(heights, {(r, c) for r in range(200) for c in range(200)})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
