from itertools import permutations, product
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_finish(n, prerequisites, expected, solver=None):
    solver = solver or Solution()
    check(lambda: solver.canFinish(n, [pair[:] for pair in prerequisites]), expected,
          inputs={"numCourses": n, "prerequisites": prerequisites})


@pytest.mark.parametrize("n,prerequisites,expected", [
    param(2, [[1, 0]], True, id="example-1"),
    param(2, [[1, 0], [0, 1]], False, id="example-2"),
    param(1, [], True, id="single-course"),
    param(1, [[0, 0]], False, id="self-loop"),
    param(5, [], True, id="no-prerequisites"),
    param(4, [[1, 0], [2, 0], [3, 1], [3, 2]], True, id="diamond"),
    param(5, [[1, 0], [3, 2], [2, 3]], False, id="cycle-in-other-component"),
    param(4, [[1, 0], [2, 1], [3, 2], [1, 3]], False, id="cycle-after-free-course"),
    param(4, [[0, 3], [1, 3], [2, 0], [2, 1]], True, id="shared-prerequisite"),
])
def test_examples_and_cycle_shapes(n, prerequisites, expected):
    """Examples and edge cases: the two LeetCode examples plus a self-loop, no prerequisites, diamonds, and
    cycles that are or are not connected to course 0. The answer is True exactly when there is no cycle."""
    check_finish(n, prerequisites, expected)


def permutation_oracle(n, prerequisites):
    # Exhaust all schedules, independent of cycle detection or indegrees.
    for order in permutations(range(n)):
        position = {course: i for i, course in enumerate(order)}
        if all(position[b] < position[a] for a, b in prerequisites):
            return True
    return False


def test_all_directed_graphs_up_to_three_courses():
    """Brute-force check: every directed graph on 1-3 courses, self-loops included, compared against trying
    every ordering of the courses. One Solution object is reused."""
    solver = Solution()
    for n in range(1, 4):
        possible = list(product(range(n), repeat=2))
        for mask in range(1 << len(possible)):
            edges = [list(edge) for bit, edge in enumerate(possible) if mask & (1 << bit)]
            check_finish(n, edges, permutation_oracle(n, edges), solver)


def test_seeded_four_course_graphs():
    """Brute-force check: 100 random directed graphs on 4 courses with 0-16 edges, compared against trying
    every ordering."""
    rng = Random(207)
    possible = list(product(range(4), repeat=2))
    solver = Solution()
    for _ in range(100):
        edges = [list(edge) for edge in rng.sample(possible, rng.randrange(17))]
        check_finish(4, edges, permutation_oracle(4, edges), solver)


def test_maximum_course_chain_and_back_edge():
    """Performance: a chain of 2,000 courses (True), then the same chain plus one edge that closes it into a
    cycle (False)."""
    solver = Solution()
    chain = [[course, course - 1] for course in range(1, 2000)]
    check_finish(2000, chain, True, solver)
    cyclic = chain + [[0, 1999]]
    check(lambda: solver.canFinish(2000, cyclic), False, inputs={"numCourses": 2000, "prerequisites": cyclic})


def test_many_prerequisites():
    """Performance: 5,000 edges forming a dense acyclic graph on courses 0-100, out of 2,000 courses; the
    answer is True."""
    edges = [[a, b] for a in range(101) for b in range(a)][:5000]
    assert len(edges) == 5000
    check(lambda: Solution().canFinish(2000, edges), True, inputs={"numCourses": 2000, "prerequisites": edges})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
