from itertools import combinations
from random import Random

from problem import DetectSquares


def test_official_operations():
    squares = DetectSquares()
    for point in ([3,10],[11,2],[3,2]):
        assert squares.add(point) is None
    assert squares.count([11,10]) == 1
    assert squares.count([14,8]) == 0
    assert squares.add([11,2]) is None
    assert squares.count([11,10]) == 2


def test_multiplicities_and_query_is_not_inserted():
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
    squares = DetectSquares()
    for point in ([0,1],[1,0],[1,1]):
        for _ in range(999):
            squares.add(point)
    assert squares.count([0,0]) == 999**3


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
