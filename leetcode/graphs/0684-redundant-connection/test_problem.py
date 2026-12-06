from itertools import combinations
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_redundant(edges, expected, solver=None):
    solver = solver or Solution()
    check(lambda: solver.findRedundantConnection([edge[:] for edge in edges]), expected,
          inputs={"edges": edges})


@pytest.mark.parametrize("edges,expected", [
    param([[1, 2], [1, 3], [2, 3]], [2, 3], id="example-1"),
    param([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]], [1, 4], id="example-2"),
    param([[1, 2], [2, 3], [1, 3]], [1, 3], id="triangle-closed-by-1-3"),
    param([[2, 3], [3, 4], [2, 4], [1, 2]], [2, 4], id="tree-edge-listed-last"),
    param([[1, 4], [3, 4], [1, 2], [2, 3]], [2, 3], id="square-closed-last"),
    param([[1, 3], [1, 2], [2, 3]], [2, 3], id="triangle-listed-out-of-order"),
])
def test_examples_and_last_cycle_edge(edges, expected):
    """Examples and edge cases: the two LeetCode examples plus small cycles listed in different orders, with
    and without a tree edge after the cycle. The answer is the last edge in the input that lies on the cycle."""
    check_redundant(edges, expected)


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
    """Brute-force check: every connected graph with n nodes and n edges for n = 3-5, each in 3 shuffled
    orders, compared against removing the latest edge that leaves a tree."""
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
                check_redundant(edges, expected, solver)


def test_seeded_larger_trees_plus_edge():
    """Brute-force check: 80 random trees on 6-25 nodes plus one extra edge, shuffled, compared against
    removing the latest edge that leaves a tree."""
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
        check_redundant(edges, expected, solver)


def test_maximum_length_cycle():
    """Performance: 1,000 nodes in a single cycle, the path 1-2-...-1000 closed by [1, 1000]; the answer is
    [1, 1000]."""
    edges = [[i, i + 1] for i in range(1, 1000)] + [[1, 1000]]
    check(lambda: Solution().findRedundantConnection(edges), [1, 1000], inputs={"edges": edges})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
