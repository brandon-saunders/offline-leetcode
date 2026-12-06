from itertools import permutations
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_order(n, edges, expected, solver=None):
    """expected is one valid order, or [] when the prerequisites contain a cycle."""
    solver = solver or Solution()
    possible = bool(expected)

    def valid(result):
        assert isinstance(result, list), f"the answer must be a list, not {type(result).__name__}"
        if not possible:
            assert result == [], "the prerequisites contain a cycle, so the answer must be []"
            return True
        assert len(result) == n, f"the order has {len(result)} courses, not {n}"
        assert set(result) == set(range(n)), f"the order must contain each course 0..{n - 1} exactly once"
        positions = {course: index for index, course in enumerate(result)}
        for after, before in edges:
            assert positions[before] < positions[after], f"course {before} must come before course {after}"
        return True

    check(lambda: solver.findOrder(n, [edge[:] for edge in edges]), expected,
          inputs={"numCourses": n, "prerequisites": edges}, valid=valid,
          note="any order that respects every prerequisite" if possible else None)


@pytest.mark.parametrize("n,edges,expected", [
    param(2, [[1, 0]], [0, 1], id="example-1"),
    param(4, [[1, 0], [2, 0], [3, 1], [3, 2]], [0, 1, 2, 3], id="example-2"),
    param(1, [], [0], id="example-3"),
    param(6, [], [0, 1, 2, 3, 4, 5], id="no-prerequisites"),
    param(2, [[1, 0], [0, 1]], [], id="two-cycle"),
    param(5, [[1, 0], [3, 2], [2, 3]], [], id="cycle-in-other-component"),
    param(4, [[0, 3], [1, 3], [2, 0], [2, 1]], [3, 0, 1, 2], id="shared-prerequisite"),
    param(5, [[1, 0], [2, 1], [3, 2], [0, 3]], [], id="four-cycle-plus-free-course"),
])
def test_examples_and_order_contract(n, edges, expected):
    """Examples and edge cases: the three LeetCode examples plus no prerequisites, cycles inside and outside
    the main component, and a shared prerequisite. Any valid order is accepted; a cycle must give []."""
    check_order(n, edges, expected)


def first_valid_permutation(n, edges):
    for order in permutations(range(n)):
        positions = {course: index for index, course in enumerate(order)}
        if all(positions[b] < positions[a] for a, b in edges):
            return list(order)
    return []


def test_exhaustive_small_graphs():
    """Brute-force check: every directed graph without self-loops on 1-3 courses, checking that the returned
    order lists every course once and respects every edge, or is [] when no order exists. One Solution is reused."""
    solver = Solution()
    for n in range(1, 4):
        possible = [(a, b) for a in range(n) for b in range(n) if a != b]
        for mask in range(1 << len(possible)):
            edges = [list(edge) for bit, edge in enumerate(possible) if mask & (1 << bit)]
            check_order(n, edges, first_valid_permutation(n, edges), solver)


def test_seeded_graphs():
    """Brute-force check: 120 random directed graphs on 4 courses with 0-12 edges, checked the same way as the
    exhaustive test."""
    rng = Random(210)
    solver = Solution()
    possible = [(a, b) for a in range(4) for b in range(4) if a != b]
    for _ in range(120):
        edges = [list(edge) for edge in rng.sample(possible, rng.randrange(13))]
        check_order(4, edges, first_valid_permutation(4, edges), solver)


def test_maximum_chain_and_disconnected_courses():
    """Performance: a 2,000-course chain where only one order works, then 2,000 courses with a single edge."""
    check_order(2000, [[i, i - 1] for i in range(1, 2000)], list(range(2000)))
    check_order(2000, [[1, 0]], list(range(2000)))


def test_dense_dag_and_cycle():
    """Performance: a complete DAG on 100 courses (4,950 edges) with one valid order, then the same graph plus
    [0, 99], which creates a cycle."""
    edges = [[a, b] for a in range(100) for b in range(a)]
    check_order(100, edges, list(range(100)))
    check_order(100, edges + [[0, 99]], [])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
