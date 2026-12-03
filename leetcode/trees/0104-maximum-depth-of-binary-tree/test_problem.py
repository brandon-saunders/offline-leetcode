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
    ([3, 9, 20, None, None, 15, 7], 3),
    ([1, None, 2], 2),
    ([], 0),
    ([0], 1),
    ([1, 2, 3, 4, None, None, None, 5], 4),
    ([-100, 100, -100], 2),
])
def test_examples_and_node_count_depth(values, expected):
    assert Solution().maxDepth(tree(values)) == expected


@pytest.mark.parametrize("side", ["left", "right"])
def test_maximum_chain(side):
    root = chain([0] * 10_000, side)
    assert Solution().maxDepth(root) == 10_000


def test_complete_tree():
    assert Solution().maxDepth(tree([1] * 8191)) == 13


def test_seeded_shapes():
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
