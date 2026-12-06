from collections import deque

import pytest
from pytest import param

from problem import TreeNode, Solution
from testinfo import check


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
    param([0], True, id="single-node"),
    param([0, -10_000, 10_000], True, id="full-three-nodes"),
    param([1, 2, None, 3], False, id="left-chain-of-three"),
    param([1, 2, 3, 4, None, None, 5, 6, None, None, 7], False, id="root-even-but-child-uneven"),
])
def test_examples_and_descendant_imbalance(values, expected):
    """Examples and edge cases: the three LeetCode examples plus a single node, a full three-node tree,
    a three-node chain, and a tree that is even at the root but uneven at a child."""
    check_answer(Solution(), tree(values), expected)


def check_answer(solver, root, expected):
    check(lambda: solver.isBalanced(root), expected, inputs={"root": root})


def test_maximum_depth_and_wide_balance():
    """Edge cases: a 5,000-node right chain (unbalanced) and a perfect 4,095-node tree (balanced)."""
    check_answer(Solution(), chain([0] * 5000), False)
    check_answer(Solution(), tree([0] * 4095), True)


def test_seeded_shapes_against_recomputed_heights():
    """Brute-force check: 80 random trees of 0-79 nodes (seed 110), compared against a top-down check that
    recomputes both subtree heights at every node."""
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
        check_answer(solver, root, balanced(root))


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
