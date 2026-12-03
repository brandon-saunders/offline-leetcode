from itertools import permutations, product
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize("n,prerequisites,expected", [
    (2, [[1, 0]], True),
    (2, [[1, 0], [0, 1]], False),
    (1, [], True),
    (1, [[0, 0]], False),
    (5, [], True),
    (4, [[1, 0], [2, 0], [3, 1], [3, 2]], True),
    (5, [[1, 0], [3, 2], [2, 3]], False),
    (4, [[1, 0], [2, 1], [3, 2], [1, 3]], False),
    (4, [[0, 3], [1, 3], [2, 0], [2, 1]], True),
])
def test_examples_and_cycle_shapes(n, prerequisites, expected):
    assert Solution().canFinish(n, [pair[:] for pair in prerequisites]) is expected


def permutation_oracle(n, prerequisites):
    # Exhaust all schedules, independent of cycle detection or indegrees.
    for order in permutations(range(n)):
        position = {course: i for i, course in enumerate(order)}
        if all(position[b] < position[a] for a, b in prerequisites):
            return True
    return False


def test_all_directed_graphs_up_to_three_courses():
    solver = Solution()
    for n in range(1, 4):
        possible = list(product(range(n), repeat=2))
        for mask in range(1 << len(possible)):
            edges = [list(edge) for bit, edge in enumerate(possible) if mask & (1 << bit)]
            assert solver.canFinish(n, [edge[:] for edge in edges]) is permutation_oracle(n, edges)


def test_seeded_four_course_graphs():
    rng = Random(207)
    possible = list(product(range(4), repeat=2))
    solver = Solution()
    for _ in range(100):
        edges = [list(edge) for edge in rng.sample(possible, rng.randrange(17))]
        assert solver.canFinish(4, [edge[:] for edge in edges]) is permutation_oracle(4, edges)


def test_maximum_course_chain_and_back_edge():
    solver = Solution()
    chain = [[course, course - 1] for course in range(1, 2000)]
    assert solver.canFinish(2000, [edge[:] for edge in chain]) is True
    assert solver.canFinish(2000, chain + [[0, 1999]]) is False


def test_many_prerequisites():
    edges = [[a, b] for a in range(101) for b in range(a)][:5000]
    assert len(edges) == 5000
    assert Solution().canFinish(2000, edges) is True


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
