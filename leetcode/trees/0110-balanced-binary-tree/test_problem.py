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
    param([3, 9, 20, None, None, 15, 7], True, id="example-1"),
    param([1, 2, 2, 3, 3, None, None, 4, 4], False, id="example-2"),
    param([], True, id="example-3"),
    param([0], True, id="single-node", marks=hint("A single node has two empty subtrees of height 0, so it is balanced.")),
    param([0, -10_000, 10_000], True, id="full-three-nodes", marks=hint("Two leaf children of equal height; the values at the limits do not matter.")),
    param([1, 2, None, 3], False, id="left-chain-of-three", marks=hint("At the root the left height is 2 and the right height is 0, a difference of 2.")),
    param([1, 2, 3, 4, None, None, 5, 6, None, None, 7], False, id="root-even-but-child-uneven", marks=hint("Both root subtrees have height 3, but node 2 has a left height of 2 and a right height of 0.")),
])
def test_examples_and_descendant_imbalance(values, expected):
    """Examples and edge cases: the three LeetCode examples plus a single node, a full three-node tree,
    a three-node chain, and a tree that is even at the root but uneven at a child.

    - Check the height difference at every node, not only the root. Comparing only the root's two subtree heights passes root-even-but-child-uneven.
    - Height counts nodes: None is 0 and a leaf is 1. Allow a difference of 1 (use > 1 to reject, not >= 1).
    - Return a real bool. The test compares with `is`, so returning a height or -1 directly fails.
    """
    assert Solution().isBalanced(tree(values)) is expected


def test_maximum_depth_and_wide_balance():
    """Edge cases: a 5,000-node right chain (unbalanced) and a perfect 4,095-node tree (balanced).

    - The chain is 5,000 levels deep. A recursive solution relies on the raised recursion limit; an iterative postorder avoids it.
    - Recomputing height(node) separately at every node is O(n log n) on the perfect tree and O(n^2) in the worst case. Return the height and the balanced flag from one postorder pass.
    """
    assert Solution().isBalanced(chain([0] * 5000)) is False
    assert Solution().isBalanced(tree([0] * 4095)) is True


def test_seeded_shapes_against_recomputed_heights():
    """Brute-force check: 80 random trees of 0-79 nodes (seed 110), compared against a top-down check that
    recomputes both subtree heights at every node.

    - If you use -1 as an "unbalanced" sentinel, pass it up as soon as either child returns -1. Otherwise 1 + max(-1, h) hides the imbalance.
    - Imbalance deep in one subtree must make the whole tree unbalanced. Combine child results with `and`.
    """
    from random import Random

    def height(node):
        if node is None:
            return 0
        return 1 + max(height(node.left), height(node.right))

    def balanced(node):
        if node is None:
            return True
        return (abs(height(node.left) - height(node.right)) <= 1
                and balanced(node.left) and balanced(node.right))

    rng = Random(110)
    solver = Solution()
    for count in range(80):
        root = random_tree(rng, count, -10_000, 10_000)
        assert solver.isBalanced(root) is balanced(root)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
