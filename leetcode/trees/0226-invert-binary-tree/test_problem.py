from collections import deque
import random

import pytest
from pytest import param

from problem import TreeNode, Solution

hint = pytest.mark.hint


def build(values):
    if not values:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    index = 1
    while queue and index < len(values):
        node = queue.popleft()
        for side in ("left", "right"):
            if index < len(values):
                value = values[index]
                index += 1
                if value is not None:
                    child = TreeNode(value)
                    setattr(node, side, child)
                    queue.append(child)
    return root


def shape(root):
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(None if node is None else node.val)
        if node is not None:
            queue.extend((node.left, node.right))
    while result and result[-1] is None:
        result.pop()
    return result


def random_tree(rng, count, values):
    if count == 0:
        return None
    made = [TreeNode(values(i)) for i in range(count)]
    slots = [(made[0], "left"), (made[0], "right")]
    for child in made[1:]:
        index = rng.randrange(len(slots))
        parent, side = slots.pop(index)
        setattr(parent, side, child)
        slots.extend(((child, "left"), (child, "right")))
    return made[0]


@pytest.mark.parametrize("values, expected", [
    param([4,2,7,1,3,6,9], [4,7,2,9,6,3,1], id="example-1"),
    param([2,1,3], [2,3,1], id="example-2"),
    param([], [], id="example-3-empty"),
    param([0], [0], id="single-node", marks=hint("A lone node has no children to swap; return it unchanged.")),
    param([1,2,None,3], [1,None,2,None,3], id="left-chain",
          marks=hint("A left-only chain must become a right-only chain; every level swaps, not just the root.")),
    param([-100,100,-100,None,0], [-100,-100,100,None,None,0], id="negatives-and-missing-child",
          marks=hint("Duplicate and negative values: swap the child links, not the values, so the 0 moves with its parent.")),
])
def test_examples_and_shapes(values, expected):
    """Examples and edge cases: the three LeetCode examples plus a single node, a left-only chain, and a
    tree with a missing child. The result's level-order list must match the mirrored tree.

    - Return the root. Returning None (or nothing) for a non-empty tree gives an empty list here.
    - Swap the children at every node, not only at the root. Recurse or push both children after the swap.
    - Handle root = None first; the empty tree must return None without touching .left.
    - Swap the child pointers. Swapping only the values breaks when one child is missing.
    """
    root = build(values)
    result = Solution().invertTree(root)
    assert shape(result) == expected


def test_reflection_on_random_trees():
    """Brute-force check: random trees of 0-100 nodes (seed 226), compared against a recursive mirror
    built before the call, where each node's left becomes its right and vice versa.

    - A swap done twice cancels out. If you swap and then also recurse into children in a way that swaps them back, deep levels end up unchanged.
    - Iterative versions must push every non-None child, both the new left and the new right, or some subtrees are skipped.
    - Assigning root.left = invert(root.right) before saving the old root.left loses the left subtree; use a tuple swap or a temp variable.
    """
    rng = random.Random(226)
    for count in range(101):
        root = random_tree(rng, count, lambda _: rng.randint(-100,100))
        def reflected(node):
            if node is None:
                return None
            return (node.val, reflected(node.right), reflected(node.left))
        expected = reflected(root)
        result = Solution().invertTree(root)
        def structure(node):
            return None if node is None else (node.val, structure(node.left), structure(node.right))
        assert structure(result) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
