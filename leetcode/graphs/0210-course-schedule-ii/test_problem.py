from itertools import permutations
from random import Random

import pytest

from problem import Solution


def check_order(n, edges, possible, solver=None):
    solver = solver or Solution()
    result = solver.findOrder(n, [edge[:] for edge in edges])
    assert isinstance(result, list)
    if not possible:
        assert result == []
        return
    assert len(result) == n
    assert set(result) == set(range(n))
    positions = {course: index for index, course in enumerate(result)}
    assert all(positions[before] < positions[after] for after, before in edges)


@pytest.mark.parametrize("n,edges,possible", [
    (2, [[1, 0]], True),
    (4, [[1, 0], [2, 0], [3, 1], [3, 2]], True),
    (1, [], True),
    (6, [], True),
    (2, [[1, 0], [0, 1]], False),
    (5, [[1, 0], [3, 2], [2, 3]], False),
    (4, [[0, 3], [1, 3], [2, 0], [2, 1]], True),
    (5, [[1, 0], [2, 1], [3, 2], [0, 3]], False),
])
def test_examples_and_order_contract(n, edges, possible):
    check_order(n, edges, possible)


def any_valid_permutation(n, edges):
    for order in permutations(range(n)):
        positions = {course: index for index, course in enumerate(order)}
        if all(positions[b] < positions[a] for a, b in edges):
            return True
    return False


def test_exhaustive_small_graphs():
    solver = Solution()
    for n in range(1, 4):
        possible = [(a, b) for a in range(n) for b in range(n) if a != b]
        for mask in range(1 << len(possible)):
            edges = [list(edge) for bit, edge in enumerate(possible) if mask & (1 << bit)]
            check_order(n, edges, any_valid_permutation(n, edges), solver)


def test_seeded_graphs():
    rng = Random(210)
    solver = Solution()
    possible = [(a, b) for a in range(4) for b in range(4) if a != b]
    for _ in range(120):
        edges = [list(edge) for edge in rng.sample(possible, rng.randrange(13))]
        check_order(4, edges, any_valid_permutation(4, edges), solver)


def test_maximum_chain_and_disconnected_courses():
    check_order(2000, [[i, i - 1] for i in range(1, 2000)], True)
    check_order(2000, [[1, 0]], True)


def test_dense_dag_and_cycle():
    edges = [[a, b] for a in range(100) for b in range(a)]
    check_order(100, edges, True)
    check_order(100, edges + [[0, 99]], False)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
