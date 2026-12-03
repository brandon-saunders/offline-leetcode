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
    ([3, 9, 20, None, None, 15, 7], [[3], [9, 20], [15, 7]]),
    ([1], [[1]]),
    ([], []),
    ([1, 2, 3, None, 4, 5], [[1], [2, 3], [4, 5]]),
    ([0, -1000, 1000, -1000, None, None, 1000], [[0], [-1000, 1000], [-1000, 1000]]),
])
def test_examples_and_sparse_levels(values, expected):
    assert Solution().levelOrder(tree(values)) == expected


def test_maximum_width_and_depth():
    values = [i - 1000 for i in range(2000)]
    expected = []
    start, width = 0, 1
    while start < len(values):
        expected.append(values[start:start + width])
        start += width
        width *= 2
    assert Solution().levelOrder(tree(values)) == expected
    assert Solution().levelOrder(chain([0] * 2000, "left")) == [[0]] * 2000


def test_seeded_shapes():
    from random import Random

    rng = Random(102)
    solver = Solution()
    for count in range(80):
        root = random_tree(rng, count, -1000, 1000)
        assert solver.levelOrder(root) == depth_groups(root)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
