from itertools import combinations

import pytest

from problem import Node, Solution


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
    [[2, 4], [1, 3], [2, 4], [1, 3]],
    [[]],
    [],
    [[2], [1]],
    [[2, 3], [1, 3], [1, 2]],
    [[2, 3, 4], [1, 5], [1, 5], [1, 5], [2, 3, 4]],
])
def test_examples_and_shared_neighbors(adjacency):
    check_clone(adjacency)


def test_all_small_connected_graphs():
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
    check_clone([[j for j in range(1, 101) if j != i] for i in range(1, 101)])


def test_repeated_calls_are_independent():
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
