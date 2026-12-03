from itertools import combinations
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize("edges,expected", [
    ([[1, 2], [1, 3], [2, 3]], [2, 3]),
    ([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]], [1, 4]),
    ([[1, 2], [2, 3], [1, 3]], [1, 3]),
    ([[2, 3], [3, 4], [2, 4], [1, 2]], [2, 4]),
    ([[1, 4], [3, 4], [1, 2], [2, 3]], [2, 3]),
    ([[1, 3], [1, 2], [2, 3]], [2, 3]),
])
def test_examples_and_last_cycle_edge(edges, expected):
    assert Solution().findRedundantConnection([edge[:] for edge in edges]) == expected


def connected(n, edges):
    reached = {1}
    for _ in range(n):
        for a, b in edges:
            if a in reached or b in reached:
                reached.update((a, b))
    return len(reached) == n


def removal_oracle(edges):
    n = len(edges)
    # There are n - 1 edges after removal, so connectedness proves it is a tree.
    for index in range(n - 1, -1, -1):
        remaining = edges[:index] + edges[index + 1:]
        if connected(n, remaining):
            return edges[index]
    raise AssertionError("Generated input must be a tree plus one edge")


def test_all_small_unicyclic_graphs_in_varied_orders():
    rng = Random(684)
    solver = Solution()
    for n in range(3, 6):
        for chosen in combinations(combinations(range(1, n + 1), 2), n):
            if not connected(n, chosen):
                continue
            for _ in range(3):
                edges = [list(edge) for edge in chosen]
                rng.shuffle(edges)
                expected = removal_oracle(edges)
                assert solver.findRedundantConnection([edge[:] for edge in edges]) == expected


def test_seeded_larger_trees_plus_edge():
    rng = Random(1684)
    solver = Solution()
    for _ in range(80):
        n = rng.randint(6, 25)
        edges = [[rng.randrange(1, vertex), vertex] for vertex in range(2, n + 1)]
        present = {tuple(edge) for edge in edges}
        choices = [edge for edge in combinations(range(1, n + 1), 2) if edge not in present]
        edges.append(list(rng.choice(choices)))
        rng.shuffle(edges)
        expected = removal_oracle(edges)
        assert solver.findRedundantConnection([edge[:] for edge in edges]) == expected


def test_maximum_length_cycle():
    edges = [[i, i + 1] for i in range(1, 1000)] + [[1, 1000]]
    assert Solution().findRedundantConnection(edges) == [1, 1000]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
