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


@pytest.mark.parametrize("values, expected", [
    ([3, 9, 20, None, None, 15, 7], True),
    ([1, 2, 2, 3, 3, None, None, 4, 4], False),
    ([], True),
    ([0], True),
    ([0, -10_000, 10_000], True),
    ([1, 2, None, 3], False),
    ([1, 2, 3, 4, None, None, 5, 6, None, None, 7], False),
])
def test_examples_and_descendant_imbalance(values, expected):
    assert Solution().isBalanced(tree(values)) is expected


def test_maximum_depth_and_wide_balance():
    assert Solution().isBalanced(chain([0] * 5000)) is False
    assert Solution().isBalanced(tree([0] * 4095)) is True


def test_seeded_shapes_against_recomputed_heights():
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
