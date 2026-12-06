from itertools import combinations

import pytest
from pytest import param

from problem import Node, Solution
from testinfo import check


def check_clone(adjacency, solver=None):
    originals = [Node(i + 1) for i in range(len(adjacency))]
    for node, neighbors in zip(originals, adjacency):
        node.neighbors = [originals[value - 1] for value in neighbors]
    lists_before = [node.neighbors for node in originals]
    snapshots = [list(node.neighbors) for node in originals]
    solver = solver or Solution()
    start = originals[0] if originals else None

    def valid(copied):
        if not originals:
            assert copied is None, "an empty graph (node is None) must return None"
            return True
        assert copied is not None, "the clone of a non-empty graph is None"
        assert isinstance(copied, Node), "cloneGraph must return a Node"
        assert copied.val == 1, f"the returned node has val {copied.val}, not 1"
        found = {}
        stack = [copied]
        original_set = set(originals)
        while stack:
            node = stack.pop()
            assert isinstance(node, Node), f"a neighbor in the clone is {type(node).__name__}, not Node"
            assert node not in original_set, f"node {node.val} in the clone is an original node, not a copy"
            if node.val in found:
                assert found[node.val] is node, f"node {node.val} has more than one clone"
                continue
            found[node.val] = node
            assert 1 <= node.val <= len(originals), f"the clone has a node with val {node.val}, which is not in the graph"
            assert all(node.neighbors is not original.neighbors for original in originals), \
                f"clone {node.val} shares its neighbors list with an original node"
            assert sorted(neighbor.val for neighbor in node.neighbors) == sorted(adjacency[node.val - 1]), \
                f"clone {node.val} has neighbors {sorted(n.val for n in node.neighbors)}, " \
                f"not {sorted(adjacency[node.val - 1])}"
            stack.extend(node.neighbors)
        assert set(found) == set(range(1, len(originals) + 1)), \
            f"the clone reaches nodes {sorted(found)}, not 1..{len(originals)}"
        assert len({id(node.neighbors) for node in found.values()}) == len(found), \
            "two clones share one neighbors list"
        for node, old_list, snapshot in zip(originals, lists_before, snapshots):
            assert node.neighbors is old_list, f"original node {originals.index(node) + 1}'s neighbors list was replaced"
            assert node.neighbors == snapshot, f"original node {originals.index(node) + 1}'s neighbors were changed"
            assert node.val == originals.index(node) + 1, f"an original node's val was changed to {node.val}"
        # A mutation of the clone's own list and value must not leak to the input.
        copied.val = -1
        copied.neighbors.clear()
        assert originals[0].val == 1, "changing the clone's val changed the original node"
        assert originals[0].neighbors == snapshots[0], "clearing the clone's neighbors changed the original node"
        return True

    check(lambda: solver.cloneGraph(start), adjacency if originals else None,
          inputs={"node": start}, valid=valid, note="a deep copy: new nodes with the same adjacency")


@pytest.mark.parametrize("adjacency", [
    param([[2, 4], [1, 3], [2, 4], [1, 3]], id="example-1"),
    param([[]], id="example-2"),
    param([], id="example-3"),
    param([[2], [1]], id="two-nodes"),
    param([[2, 3], [1, 3], [1, 2]], id="triangle"),
    param([[2, 3, 4], [1, 5], [1, 5], [1, 5], [2, 3, 4]], id="shared-neighbors"),
])
def test_examples_and_shared_neighbors(adjacency):
    """Examples and edge cases: the three LeetCode examples (a 4-cycle, one node, no node) plus 2-node,
    triangle, and shared-neighbor graphs. Checks that every clone is a new Node with its own neighbors list."""
    check_clone(adjacency)


def test_all_small_connected_graphs():
    """Brute-force check: every connected undirected graph on 1-4 nodes, checked edge by edge against the
    input, reusing one Solution object for all calls."""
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
    """Performance: the complete graph on 100 nodes (4,950 edges); every node is a neighbor of every other."""
    check_clone([[j for j in range(1, 101) if j != i] for i in range(1, 101)])


def test_repeated_calls_are_independent():
    """Edge case: cloneGraph called twice on the same single node with one Solution object must return two
    different new nodes with separate empty neighbor lists."""
    node = Node(1)
    solver = Solution()

    def valid_first(copied):
        assert copied is not None and copied is not node, "the clone must be a new Node, not the input node"
        assert copied.val == 1, f"the clone has val {copied.val}, not 1"
        assert copied.neighbors == [], "the clone of a lone node must have no neighbors"
        return True

    first = check(lambda: solver.cloneGraph(node), [[]], inputs={"node": node}, valid=valid_first,
                  note="a new Node with val 1 and no neighbors")

    def valid_second(copied):
        assert copied is not None and copied is not node, "the clone must be a new Node, not the input node"
        assert copied is not first, "the second call returned the same node as the first call"
        assert copied.val == 1, f"the clone has val {copied.val}, not 1"
        assert copied.neighbors == [], "the clone of a lone node must have no neighbors"
        assert copied.neighbors is not first.neighbors, "the two clones share one neighbors list"
        return True

    check(lambda: solver.cloneGraph(node), [[]], inputs={"node": node}, valid=valid_second,
          note="a second new Node, separate from the first call's clone")


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
