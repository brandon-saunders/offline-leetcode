from itertools import combinations
from random import Random

from problem import DetectSquares
from testinfo import run_ops


def test_official_operations():
    """Examples: the LeetCode sequence. Add (3,10), (11,2), (3,2); count((11,10)) is 1 and
    count((14,8)) is 0; after adding (11,2) again, count((11,10)) is 2. add returns None."""
    run_ops(
        DetectSquares,
        ["DetectSquares", "add", "add", "add", "count", "count", "add", "count"],
        [[], [[3,10]], [[11,2]], [[3,2]], [[11,10]], [[14,8]], [[11,2]], [[11,10]]],
        [None, None, None, None, 1, 0, None, 2],
    )


def test_multiplicities_and_query_is_not_inserted():
    """Edge cases: duplicates multiply. With (0,2) x2, (2,0) x3, (2,2) x4 and (0,0) x5, count((0,0)) is
    2*3*4 = 24 and count((2,2)) is 2*3*5 = 30. Counting twice gives the same answer, and a new object
    starts empty."""
    ops, args, expected = ["DetectSquares", "count"], [[], [[0,0]]], [None, 0]
    for point, copies in [([0,2],2),([2,0],3),([2,2],4),([0,0],5)]:
        for _ in range(copies):
            ops.append("add"), args.append([list(point)]), expected.append(None)
    ops += ["count", "count", "count"]
    args += [[[0,0]], [[0,0]], [[2,2]]]
    expected += [24, 24, 30]
    run_ops(DetectSquares, ops, args, expected)
    run_ops(DetectSquares, ["DetectSquares", "count"], [[], [[0,0]]], [None, 0])


def test_all_quadrants_rectangles_and_degenerate_points():
    """Edge cases: a 3x3 block around (500,500) gives one unit square in each of the four quadrants
    (answer 4). A 2x1 rectangle with (0,0) added twice gives 0."""
    block = [[500,500],[499,499],[499,500],[500,499],
             [501,499],[501,500],[501,501],[500,501],[499,501]]
    run_ops(
        DetectSquares,
        ["DetectSquares"] + ["add"] * len(block) + ["count"],
        [[]] + [[point] for point in block] + [[[500,500]]],
        [None] * (len(block) + 1) + [4],
    )
    rectangle = [[0,1],[2,0],[2,1],[0,0],[0,0]]
    run_ops(
        DetectSquares,
        ["DetectSquares"] + ["add"] * len(rectangle) + ["count"],
        [[]] + [[point] for point in rectangle] + [[[0,0]]],
        [None] * (len(rectangle) + 1) + [0],
    )


def test_coordinate_extremes_and_input_value_semantics():
    """Edge cases: a 1000x1000 square at the coordinate limits, plus a caller that changes the list it
    passed to add afterwards. The stored point must stay (0,1000); count((0,0)) is 1."""

    class Caller:
        """addThenOverwrite adds the point, then overwrites the caller's list with [8, 8]."""

        def __init__(self):
            self.squares = DetectSquares()

        def addThenOverwrite(self, point):
            result = self.squares.add(point)
            point[:] = [8,8]
            return result

        def add(self, point):
            return self.squares.add(point)

        def count(self, point):
            return self.squares.count(point)

    run_ops(
        Caller,
        ["Caller", "addThenOverwrite", "add", "add", "count"],
        [[], [[0,1000]], [[1000,0]], [[1000,1000]], [[0,0]]],
        [None, None, None, None, 1],
    )


def brute(points, query):
    answer = 0
    for triple in combinations(points,3):
        corners = [tuple(query)] + [tuple(p) for p in triple]
        if len(set(corners)) != 4:
            continue
        xs, ys = sorted({p[0] for p in corners}), sorted({p[1] for p in corners})
        if len(xs) == len(ys) == 2 and xs[1]-xs[0] == ys[1]-ys[0]:
            if set(corners) == {(x,y) for x in xs for y in ys}:
                answer += 1
    return answer


def test_deterministic_stream_against_point_selections():
    """Brute-force check: 20 random streams of 18 adds on a 4x4 grid, with a count after each add,
    compared against trying every choice of three added points that forms a square with the query."""
    rng = Random(2013)
    for _ in range(20):
        ops, args, expected = ["DetectSquares"], [[]], [None]
        points = []
        for _ in range(18):
            point = [rng.randrange(4),rng.randrange(4)]
            points.append(point)
            query = [rng.randrange(4),rng.randrange(4)]
            ops += ["add", "count"]
            args += [[list(point)], [query]]
            expected += [None, brute(points,query)]
        run_ops(DetectSquares, ops, args, expected)


def test_operation_limit_multiplicity():
    """Performance: three corners each added 999 times; count((0,0)) is 999**3 = 997,002,999."""
    ops, args, expected = ["DetectSquares"], [[]], [None]
    for point in ([0,1],[1,0],[1,1]):
        ops += ["add"] * 999
        args += [[list(point)] for _ in range(999)]
        expected += [None] * 999
    ops.append("count"), args.append([[0,0]]), expected.append(999**3)
    run_ops(DetectSquares, ops, args, expected)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
