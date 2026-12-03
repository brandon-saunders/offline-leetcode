from collections import deque

import pytest

from problem import TreeNode, Solution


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
    ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7], [3, 9, 20, None, None, 15, 7]),
    ([-1], [-1], [-1]),
    ([2, 1], [1, 2], [2, 1]),
    ([1, 2], [1, 2], [1, None, 2]),
    ([0, -3000, 3000], [-3000, 0, 3000], [0, -3000, 3000]),
])
def test_examples_and_boundaries(first, second, expected):
    result = Solution().buildTree(first[:], second[:])
    assert serialize(result) == expected


def test_irregular_unique_trees():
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
    original = chain(list(range(-1500, 1500)), side)
    expected = serialize(original)
    preorder, inorder, postorder = traversals(original)
    result = Solution().buildTree(preorder, inorder)
    assert serialize(result) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
