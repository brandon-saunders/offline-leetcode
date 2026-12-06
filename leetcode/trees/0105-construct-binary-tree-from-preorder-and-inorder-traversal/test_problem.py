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


def serialize(root):
    values = []
    queue = deque([root])
    seen = set()
    while queue:
        node = queue.popleft()
        if node is None:
            values.append(None)
            continue
        assert isinstance(node, TreeNode), f"the result contains {type(node).__name__}, not a TreeNode"
        assert id(node) not in seen, "the result tree contains a cycle or a shared node"
        seen.add(id(node))
        values.append(node.val)
        queue.extend([node.left, node.right])
    while values and values[-1] is None:
        values.pop()
    return values


def traversals(root):
    preorder, inorder, postorder = [], [], []
    stack = [(root, 0)]
    while stack:
        node, phase = stack.pop()
        if node is None:
            continue
        if phase == 0:
            preorder.append(node.val)
            stack.extend([(node, 1), (node.left, 0)])
        elif phase == 1:
            inorder.append(node.val)
            stack.extend([(node, 2), (node.right, 0)])
        else:
            postorder.append(node.val)
    return preorder, inorder, postorder

@pytest.mark.parametrize("first, second, expected", [
    param([3, 9, 20, 15, 7], [9, 3, 15, 20, 7], [3, 9, 20, None, None, 15, 7], id="example-1"),
    param([-1], [-1], [-1], id="example-2"),
    param([2, 1], [1, 2], [2, 1], id="only-left-child"),
    param([1, 2], [1, 2], [1, None, 2], id="only-right-child"),
    param([0, -3000, 3000], [-3000, 0, 3000], [0, -3000, 3000], id="extreme-values"),
])
def test_examples_and_boundaries(first, second, expected):
    """Examples and edge cases: the two LeetCode examples plus two-node trees with only a left or only
    a right child, and the value limits. first is preorder and second is inorder."""
    check_build(Solution(), first, second, expected, copy=True)


def check_build(solver, preorder, inorder, expected, copy=False):
    def run():
        if copy:
            return solver.buildTree(preorder[:], inorder[:])
        return solver.buildTree(preorder, inorder)

    check(run, expected, inputs={"preorder": preorder, "inorder": inorder},
          valid=lambda result: serialize(result) == expected)


def test_irregular_unique_trees():
    """Brute-force check: 80 random tree shapes of 1-80 nodes (seed 105) with unique values from -3000
    to 3000; the rebuilt tree must serialize the same as the original."""
    from random import Random

    rng = Random(105)
    solver = Solution()
    for count in range(1, 81):
        original = random_tree(rng, count, 0, 0)
        labels = iter(rng.sample(range(-3000, 3001), count))
        pending = [original]
        while pending:
            node = pending.pop()
            node.val = next(labels)
            if node.left is not None:
                pending.append(node.left)
            if node.right is not None:
                pending.append(node.right)
        expected = serialize(original)
        preorder, inorder, postorder = traversals(original)
        check_build(solver, preorder, inorder, expected)


@pytest.mark.parametrize("side", ["left", "right"])
def test_maximum_chain(side):
    """Edge cases: a 3,000-node chain (the size limit) leaning left or right, rebuilt from its traversals."""
    original = chain(list(range(-1500, 1500)), side)
    expected = serialize(original)
    preorder, inorder, postorder = traversals(original)
    check_build(Solution(), preorder, inorder, expected)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
