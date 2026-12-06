from itertools import combinations
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("edges,expected", [
    param([[1, 2], [1, 3], [2, 3]], [2, 3], id="example-1"),
    param([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]], [1, 4], id="example-2"),
    param([[1, 2], [2, 3], [1, 3]], [1, 3], id="triangle-closed-by-1-3",
          marks=hint("[1, 3] is the edge that joins two nodes already connected, so it is the answer.")),
    param([[2, 3], [3, 4], [2, 4], [1, 2]], [2, 4], id="tree-edge-listed-last",
          marks=hint("The last edge [1, 2] is not on the cycle. Return the last cycle edge, [2, 4], not the last edge overall.")),
    param([[1, 4], [3, 4], [1, 2], [2, 3]], [2, 3], id="square-closed-last",
          marks=hint("The 4-cycle closes only when [2, 3] arrives, the last of its edges in the input.")),
    param([[1, 3], [1, 2], [2, 3]], [2, 3], id="triangle-listed-out-of-order",
          marks=hint("All three edges are on the cycle; [2, 3] comes last in the input, so it is the answer.")),
])
def test_examples_and_last_cycle_edge(edges, expected):
    """Examples and edge cases: the two LeetCode examples plus small cycles listed in different orders, with
    and without a tree edge after the cycle. The answer is the last edge in the input that lies on the cycle.

    - Process edges in input order with union-find and return the first edge whose endpoints already share a root.
    - Nodes are labeled 1..n, so size the parent array n + 1.
    - Return the edge as given, [u, v], not sorted or reversed.
    """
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
    """Brute-force check: every connected graph with n nodes and n edges for n = 3-5, each in 3 shuffled
    orders, compared against removing the latest edge that leaves a tree. The Message line shows the edges.

    - Union must link the roots: parent[find(a)] = find(b). Setting parent[a] = b loses a's earlier links and misses the cycle.
    - Reset the parent array inside findRedundantConnection; one Solution object is reused here.
    - Returning the last edge in the list fails when a tree edge comes after the cycle closes.
    """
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
                assert solver.findRedundantConnection([edge[:] for edge in edges]) == expected, repr(edges)


def test_seeded_larger_trees_plus_edge():
    """Brute-force check: 80 random trees on 6-25 nodes plus one extra edge, shuffled, compared against
    removing the latest edge that leaves a tree. The Message line shows the edges.

    - Larger trees build longer parent chains. If find does not follow parents all the way to the root, two nodes in the same tree look separate.
    - Copy the failing edges into the -d block and print the roots after each union to see where the cycle is detected.
    """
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
        assert solver.findRedundantConnection([edge[:] for edge in edges]) == expected, repr(edges)


def test_maximum_length_cycle():
    """Performance: 1,000 nodes in a single cycle, the path 1-2-...-1000 closed by [1, 1000]; the answer is
    [1, 1000].

    - Every edge before [1, 1000] joins two separate groups. If an earlier edge comes back, union is not merging roots.
    - Without path compression or union by rank, find can walk a 1,000-long chain on every call; add one of them.
    """
    edges = [[i, i + 1] for i in range(1, 1000)] + [[1, 1000]]
    assert Solution().findRedundantConnection(edges) == [1, 1000]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
