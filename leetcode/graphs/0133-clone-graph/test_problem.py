from itertools import combinations

import pytest
from pytest import param

from problem import Node, Solution

hint = pytest.mark.hint


def check_clone(adjacency, solver=None):
    originals = [Node(i + 1) for i in range(len(adjacency))]
    for node, neighbors in zip(originals, adjacency):
        node.neighbors = [originals[value - 1] for value in neighbors]
    lists_before = [node.neighbors for node in originals]
    snapshots = [list(node.neighbors) for node in originals]
    solver = solver or Solution()
    copied = solver.cloneGraph(originals[0] if originals else None)
    if not originals:
        assert copied is None
        return
    assert copied is not None and copied.val == 1
    found = {}
    stack = [copied]
    original_set = set(originals)
    while stack:
        node = stack.pop()
        assert isinstance(node, Node)
        assert node not in original_set
        if node.val in found:
            assert found[node.val] is node, "A shared vertex must have exactly one clone"
            continue
        found[node.val] = node
        assert 1 <= node.val <= len(originals)
        assert all(node.neighbors is not original.neighbors for original in originals)
        assert sorted(neighbor.val for neighbor in node.neighbors) == sorted(adjacency[node.val - 1])
        stack.extend(node.neighbors)
    assert set(found) == set(range(1, len(originals) + 1))
    assert len({id(node.neighbors) for node in found.values()}) == len(found)
    for node, old_list, snapshot in zip(originals, lists_before, snapshots):
        assert node.neighbors is old_list
        assert node.neighbors == snapshot
        assert node.val == originals.index(node) + 1
    # A mutation of the clone's own list and value must not leak to the input.
    copied.val = -1
    copied.neighbors.clear()
    assert originals[0].val == 1
    assert originals[0].neighbors == snapshots[0]


@pytest.mark.parametrize("adjacency", [
    param([[2, 4], [1, 3], [2, 4], [1, 3]], id="example-1"),
    param([[]], id="example-2"),
    param([], id="example-3"),
    param([[2], [1]], id="two-nodes",
          marks=hint("1 and 2 point at each other; the clone of 2 must point back at the same clone of 1.")),
    param([[2, 3], [1, 3], [1, 2]], id="triangle",
          marks=hint("A 3-cycle: each node is reached from two directions, so look up existing clones before creating one.")),
    param([[2, 3, 4], [1, 5], [1, 5], [1, 5], [2, 3, 4]], id="shared-neighbors",
          marks=hint("Nodes 1 and 5 share neighbors 2, 3, 4. Each of those must be cloned once and shared.")),
])
def test_examples_and_shared_neighbors(adjacency):
    """Examples and edge cases: the three LeetCode examples (a 4-cycle, one node, no node) plus 2-node,
    triangle, and shared-neighbor graphs. Checks that every clone is a new Node with its own neighbors list.

    - Return None for an empty graph (node is None), and a single new Node with no neighbors for [[]].
    - Keep a dict from original node to clone and create the clone when a node is first seen. Without it, cycles loop forever and shared nodes get two clones.
    - Give each clone a new list and append clones to it. Copying node.neighbors or appending original nodes links the clone back into the input graph.
    """
    check_clone(adjacency)


def test_all_small_connected_graphs():
    """Brute-force check: every connected undirected graph on 1-4 nodes, checked edge by edge against the
    input, reusing one Solution object for all calls.

    - Reset the original-to-clone map inside cloneGraph. Storing it on self makes a later call return clones from an earlier graph.
    - A node whose val is wrong or that appears twice means the map was keyed by val in one place and by node in another.
    - Each undirected edge must appear once in each endpoint's list; appending the clone twice for one edge doubles it.
    """
    solver = Solution()
    for n in range(1, 5):
        possible = list(combinations(range(n), 2))
        for mask in range(1 << len(possible)):
            adjacency = [[] for _ in range(n)]
            for bit, (a, b) in enumerate(possible):
                if mask & (1 << bit):
                    adjacency[a].append(b + 1)
                    adjacency[b].append(a + 1)
            reached = {1}
            for _ in range(n):
                reached |= {neighbor for value in list(reached) for neighbor in adjacency[value - 1]}
            if len(reached) == n:
                check_clone(adjacency, solver)


def test_maximum_complete_graph():
    """Performance: the complete graph on 100 nodes (4,950 edges); every node is a neighbor of every other.

    - Each node must be cloned and expanded once, O(V + E). Re-expanding a node every time it is reached does O(V * E) work here.
    - Neighbor lists must keep all 99 entries for each node.
    """
    check_clone([[j for j in range(1, 101) if j != i] for i in range(1, 101)])


def test_repeated_calls_are_independent():
    """Edge case: cloneGraph called twice on the same single node with one Solution object must return two
    different new nodes with separate empty neighbor lists.

    - Create the original-to-clone dict inside cloneGraph, not in __init__ or at class level, so the second call does not return the first clone.
    - Build each clone with Node(node.val), which gets its own empty list. Passing node.neighbors or one shared list to both clones makes the lists the same object.
    """
    node = Node(1)
    solver = Solution()
    first = solver.cloneGraph(node)
    second = solver.cloneGraph(node)
    assert first is not second and first is not node and second is not node
    assert first.val == second.val == 1
    assert first.neighbors == second.neighbors == []
    assert first.neighbors is not second.neighbors


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
