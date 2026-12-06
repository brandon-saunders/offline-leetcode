from collections import deque

import pytest
from pytest import param

from problem import TreeNode, Solution

hint = pytest.mark.hint


def tree(values):
    if not values:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        for side in ("left", "right"):
            if i < len(values) and values[i] is not None:
                child = TreeNode(values[i])
                setattr(node, side, child)
                queue.append(child)
            i += 1
    return root


def chain(values, side="right"):
    root = None
    for value in reversed(values):
        node = TreeNode(value)
        setattr(node, side, root)
        root = node
    return root


def random_tree(rng, count, low, high):
    if count == 0:
        return None
    root = TreeNode(rng.randint(low, high))
    slots = [(root, "left"), (root, "right")]
    for _ in range(count - 1):
        parent, side = slots.pop(rng.randrange(len(slots)))
        node = TreeNode(rng.randint(low, high))
        setattr(parent, side, node)
        slots.extend([(node, "left"), (node, "right")])
    return root


def depth_groups(root):
    groups = []

    def visit(node, depth):
        if node is None:
            return
        if len(groups) == depth:
            groups.append([])
        groups[depth].append(node.val)
        visit(node.left, depth + 1)
        visit(node.right, depth + 1)

    visit(root, 0)
    return groups


@pytest.mark.parametrize("values, expected", [
    param([3, 9, 20, None, None, 15, 7], 3, id="example-1"),
    param([1, None, 2], 2, id="example-2"),
    param([], 0, id="empty", marks=hint("An empty tree has depth 0.")),
    param([0], 1, id="single-node", marks=hint("One node counts as depth 1 (nodes, not edges), even with value 0.")),
    param([1, 2, 3, 4, None, None, None, 5], 4, id="deep-left-branch", marks=hint("The longest path 1, 2, 4, 5 runs down the left side; the right child 3 is a shallow leaf.")),
    param([-100, 100, -100], 2, id="negative-values", marks=hint("Values are irrelevant to depth; a root with two children has depth 2.")),
])
def test_examples_and_node_count_depth(values, expected):
    """Examples and edge cases: the two LeetCode examples plus an empty tree, a single node, a deep
    left branch next to a shallow right one, and negative values.

    - Depth counts nodes, not edges: a None child is 0 and a leaf is 1. Returning edges gives answers one too small.
    - Take the max of the left and right depths. Following only one side, or stopping at the first leaf, gives the minimum depth.
    - Test for a missing node with `is None`. A check like `if not node.val` treats value 0 as missing.
    """
    assert Solution().maxDepth(tree(values)) == expected


@pytest.mark.parametrize("side", ["left", "right"])
def test_maximum_chain(side):
    """Edge cases: a 10,000-node chain (the size limit) leaning left or right; the depth is 10,000.

    - The chain is 10,000 levels deep. Recursion works here because the repo raises the recursion limit, but an iterative BFS or stack is safer.
    - A level-by-level BFS must count every level, including the last single node.
    """
    root = chain([0] * 10_000, side)
    assert Solution().maxDepth(root) == 10_000


def test_complete_tree():
    """Edge case: a perfect tree of 8,191 nodes (2^13 - 1), which has depth 13.

    - Off-by-one: 8,191 nodes fill exactly 13 levels. Counting edges gives 12.
    - Computing depth as log2 of the node count only works for perfect trees; traverse the tree instead.
    """
    assert Solution().maxDepth(tree([1] * 8191)) == 13


def test_seeded_shapes():
    """Brute-force check: 80 random trees of 0-79 nodes (seed 104), compared against the number of
    levels found by a DFS.

    - Random trees are lopsided, so the deepest leaf can be on either side at any depth. Compare both subtrees at every node.
    - With an explicit stack, push (node, depth) pairs so each node keeps its own depth.
    """
    from random import Random

    rng = Random(104)
    solver = Solution()
    for count in range(80):
        root = random_tree(rng, count, -100, 100)
        assert solver.maxDepth(root) == len(depth_groups(root))


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
