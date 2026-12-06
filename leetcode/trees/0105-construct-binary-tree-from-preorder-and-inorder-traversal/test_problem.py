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


def serialize(root):
    values = []
    queue = deque([root])
    seen = set()
    while queue:
        node = queue.popleft()
        if node is None:
            values.append(None)
            continue
        assert isinstance(node, TreeNode)
        assert id(node) not in seen, "A result tree cannot contain cycles or shared nodes"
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
    param([2, 1], [1, 2], [2, 1], id="only-left-child", marks=hint("1 comes before the root 2 in inorder, so it is the left child and the right subtree is empty.")),
    param([1, 2], [1, 2], [1, None, 2], id="only-right-child", marks=hint("The root 1 is first in inorder, so its left subtree is empty and 2 becomes the right child.")),
    param([0, -3000, 3000], [-3000, 0, 3000], [0, -3000, 3000], id="extreme-values", marks=hint("A root with two children, values at the -3000 and 3000 limits. Preorder is root, left, right: 0, -3000, 3000.")),
])
def test_examples_and_boundaries(first, second, expected):
    """Examples and edge cases: the two LeetCode examples plus two-node trees with only a left or only
    a right child, and the value limits. first is preorder and second is inorder.

    - The next unused preorder value is the root of the current subtree. Find it in inorder: values to its left form the left subtree, values to its right the right subtree.
    - Build the left subtree before the right one when consuming preorder with a shared cursor. Building right first assigns the wrong roots.
    - Return None for an empty range (left > right). An off-by-one in the range ends puts a node on the wrong side.
    """
    result = Solution().buildTree(first[:], second[:])
    assert serialize(result) == expected


def test_irregular_unique_trees():
    """Brute-force check: 80 random tree shapes of 1-80 nodes (seed 105) with unique values from -3000
    to 3000; the rebuilt tree must serialize the same as the original.

    - When slicing arrays, the left subtree has mid - in_left nodes, so it takes preorder[1 : 1 + that count]. A wrong count shifts every later root.
    - With index ranges and a preorder cursor, keep the cursor on self or in a nonlocal so the recursive calls share it. A plain int argument does not carry back.
    - The same Solution object builds all 80 trees. Reset any cursor or map you store on self at the start of each call.
    """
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
        result = solver.buildTree(preorder, inorder)
        assert serialize(result) == expected


@pytest.mark.parametrize("side", ["left", "right"])
def test_maximum_chain(side):
    """Edge cases: a 3,000-node chain (the size limit) leaning left or right, rebuilt from its traversals.

    - The tree is 3,000 levels deep, so every split is lopsided. Check that an empty left or right range returns None cleanly.
    - Calling inorder.index() and slicing at each level is O(n^2). A value-to-index dict with index ranges is O(n).
    """
    original = chain(list(range(-1500, 1500)), side)
    expected = serialize(original)
    preorder, inorder, postorder = traversals(original)
    result = Solution().buildTree(preorder, inorder)
    assert serialize(result) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
