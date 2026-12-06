from itertools import combinations
from random import Random

from problem import DetectSquares


def test_official_operations():
    """Examples: the LeetCode sequence. Add (3,10), (11,2), (3,2); count((11,10)) is 1 and
    count((14,8)) is 0; after adding (11,2) again, count((11,10)) is 2. add returns None.

    - Store points with a count (Counter or dict), not a set. The second (11,2) must double the answer to 2.
    - For each stored point (a, b) that could be the diagonal corner, require a != x and abs(a - x) == abs(b - y), then multiply the counts of (a, b), (a, y), and (x, b).
    - Lists cannot be dict keys; convert each point to a tuple.
    """
    squares = DetectSquares()
    for point in ([3,10],[11,2],[3,2]):
        assert squares.add(point) is None
    assert squares.count([11,10]) == 1
    assert squares.count([14,8]) == 0
    assert squares.add([11,2]) is None
    assert squares.count([11,10]) == 2


def test_multiplicities_and_query_is_not_inserted():
    """Edge cases: duplicates multiply. With (0,2) x2, (2,0) x3, (2,2) x4 and (0,0) x5, count((0,0)) is
    2*3*4 = 24 and count((2,2)) is 2*3*5 = 30. Counting twice gives the same answer, and a new object
    starts empty.

    - Multiply the three corner counts; adding them, or counting each distinct point once, gives the wrong total.
    - count must not add the query point. A repeated count((0,0)) that grows means the query was stored.
    - Copies of the query point itself do not count toward its answer; only the other three corners matter.
    - Keep the counts on self, not in a class attribute, or a fresh DetectSquares() sees old points.
    """
    squares = DetectSquares()
    assert squares.count([0,0]) == 0
    for point, copies in [([0,2],2),([2,0],3),([2,2],4),([0,0],5)]:
        for _ in range(copies):
            assert squares.add(point) is None
    assert squares.count([0,0]) == 24
    assert squares.count([0,0]) == 24
    assert squares.count([2,2]) == 30
    assert DetectSquares().count([0,0]) == 0


def test_all_quadrants_rectangles_and_degenerate_points():
    """Edge cases: a 3x3 block around (500,500) gives one unit square in each of the four quadrants
    (answer 4). A 2x1 rectangle with (0,0) added twice gives 0.

    - Check diagonals in all four directions: a can be less or greater than x, and b less or greater than y.
    - Require abs(a - x) == abs(b - y); a 2x1 rectangle has unequal sides and is not a square.
    - Skip a == x. Otherwise a stored copy of the query point counts as a zero-area square.
    """
    squares = DetectSquares()
    for point in ([500,500],[499,499],[499,500],[500,499],
                  [501,499],[501,500],[501,501],[500,501],[499,501]):
        squares.add(point)
    assert squares.count([500,500]) == 4
    other = DetectSquares()
    for point in ([0,1],[2,0],[2,1],[0,0],[0,0]):
        other.add(point)
    assert other.count([0,0]) == 0


def test_coordinate_extremes_and_input_value_semantics():
    """Edge cases: a 1000x1000 square at the coordinate limits, plus a caller that changes the list it
    passed to add afterwards. The stored point must stay (0,1000); count((0,0)) is 1.

    - Store tuple(point), not the list itself. Keeping the list lets the caller change your stored point later.
    - Coordinates reach 1000; do not size a fixed grid smaller than 1001 x 1001.
    """
    squares = DetectSquares()
    point = [0,1000]
    squares.add(point)
    point[:] = [8,8]
    squares.add([1000,0])
    squares.add([1000,1000])
    assert squares.count([0,0]) == 1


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
    compared against trying every choice of three added points that forms a square with the query.

    - Many points repeat on a 4x4 grid. If counts are too low, check that duplicates are multiplied, not deduplicated.
    - If counts are too high, check that a == x (zero side) is skipped and both sides are equal.
    - The query point may already be stored; that must not change its own count.
    """
    rng = Random(2013)
    for _ in range(20):
        squares = DetectSquares()
        points = []
        for _ in range(18):
            point = [rng.randrange(4),rng.randrange(4)]
            points.append(point)
            squares.add(point)
            query = [rng.randrange(4),rng.randrange(4)]
            assert squares.count(query) == brute(points,query)


def test_operation_limit_multiplicity():
    """Performance: three corners each added 999 times; count((0,0)) is 999**3 = 997,002,999.

    - Storing every added point in a list and checking triples is far too slow. Keep a count per distinct point and loop over distinct points.
    - The answer is the product of the three counts, so store counts, not one entry per add.
    """
    squares = DetectSquares()
    for point in ([0,1],[1,0],[1,1]):
        for _ in range(999):
            squares.add(point)
    assert squares.count([0,0]) == 999**3


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
