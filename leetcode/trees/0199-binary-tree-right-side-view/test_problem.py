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
    ([1, 2, 3, None, 5, None, 4], [1, 3, 4]),
    ([1, 2, 3, 4, None, None, None, 5], [1, 3, 4, 5]),
    ([1, None, 3], [1, 3]),
    ([], []),
    ([0], [0]),
    ([1, 2, 3, 4, 5, 6, 7], [1, 3, 7]),
    ([1, 2, 3, None, 5, 6], [1, 3, 6]),
    ([1, 1, 1, 1], [1, 1, 1]),
    ([0, -100, 100], [0, 100]),
])
def test_examples_and_left_subtree_visibility(values, expected):
    assert Solution().rightSideView(tree(values)) == expected


def test_maximum_alternating_chain():
    root = TreeNode(0)
    node = root
    for value in range(1, 100):
        child = TreeNode(value)
        setattr(node, "left" if value % 2 else "right", child)
        node = child
    assert Solution().rightSideView(root) == list(range(100))


def test_seeded_shapes_against_right_first_dfs():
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
