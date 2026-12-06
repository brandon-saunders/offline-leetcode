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


@pytest.mark.parametrize("values, expected", [
    param([1, 2, 3, None, 5, None, 4], [1, 3, 4], id="example-1"),
    param([1, 2, 3, 4, None, None, None, 5], [1, 3, 4, 5], id="example-2"),
    param([1, None, 3], [1, 3], id="example-3"),
    param([], [], id="example-4"),
    param([0], [0], id="single-zero", marks=hint("One node with value 0 is visible. Test for missing nodes with `is None`, not truthiness.")),
    param([1, 2, 3, 4, 5, 6, 7], [1, 3, 7], id="perfect-tree", marks=hint("In a perfect tree the visible nodes are exactly the right edge.")),
    param([1, 2, 3, None, 5, 6], [1, 3, 6], id="rightmost-is-left-child", marks=hint("3 has no right child, so its left child 6 is the rightmost node on the bottom level, not 5.")),
    param([1, 1, 1, 1], [1, 1, 1], id="duplicate-values", marks=hint("Values repeat, so the answer has three 1s, one per level. Do not dedupe by value.")),
    param([0, -100, 100], [0, 100], id="extreme-values", marks=hint("The right child 100 hides the left child -100 at depth 1.")),
])
def test_examples_and_left_subtree_visibility(values, expected):
    """Examples and edge cases: the four LeetCode examples plus a single node, a perfect tree, a bottom
    level whose rightmost node is a left child, duplicate values, and the value limits.

    - Take the last node of every BFS level (or the first node seen per depth in a right-first DFS). Following only right pointers misses levels that exist only on the left, as in example-2.
    - Record one value per depth. Track depth by level or by len(result), not by checking whether the value was already added.
    - Return [] for an empty tree.
    """
    assert Solution().rightSideView(tree(values)) == expected


def test_maximum_alternating_chain():
    """Edge case: a 100-node chain (the size limit) that alternates left, right, left, ... from the root;
    each level has one node, so all 100 values are visible in order.

    - Half the levels are reached only through a left child. Walking right pointers stops after the root.
    - In a right-first DFS, recurse into the left child too and add a value when depth == len(result).
    """
    root = TreeNode(0)
    node = root
    for value in range(1, 100):
        child = TreeNode(value)
        setattr(node, "left" if value % 2 else "right", child)
        node = child
    assert Solution().rightSideView(root) == list(range(100))


def test_seeded_shapes_against_right_first_dfs():
    """Brute-force check: 101 random trees of 0-100 nodes (seed 199), compared against a DFS that visits
    right before left and keeps the first value at each depth.

    - In BFS, record the level size before popping and take the value of the last node in that level. Reading the queue's last element after enqueueing children gives a node from the next level.
    - In DFS, visit right before left. Visiting left first makes the leftmost node visible instead.
    """
    from random import Random

    def visible(root):
        result = []

        def visit(node, depth):
            if node is None:
                return
            if depth == len(result):
                result.append(node.val)
            visit(node.right, depth + 1)
            visit(node.left, depth + 1)

        visit(root, 0)
        return result

    rng = Random(199)
    solver = Solution()
    for count in range(101):
        root = random_tree(rng, count, -100, 100)
        assert solver.rightSideView(root) == visible(root)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
