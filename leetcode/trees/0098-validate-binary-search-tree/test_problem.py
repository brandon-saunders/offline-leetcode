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
    ([2, 1, 3], True),
    ([5, 1, 4, None, None, 3, 6], False),
    ([5, 1, 7, None, None, 4, 8], False),
    ([5, 3, 8, 1, 6], False),
    ([2, 2, 3], False),
    ([2, 1, 2], False),
    ([0, -(2**31), 2**31 - 1], True),
    ([-(2**31)], True),
    ([2**31 - 1], True),
    ([0, -1, 1, None, None, 0, 2], False),
])
def test_examples_and_ordering(values, expected):
    assert Solution().isValidBST(tree(values)) is expected


def test_solution_can_be_reused():
    solver = Solution()
    assert solver.isValidBST(tree([10, 5, 20])) is True
    assert solver.isValidBST(tree([0, -1, 1])) is True
    assert solver.isValidBST(tree([0, 0])) is False


def test_maximum_chain():
    assert Solution().isValidBST(chain(list(range(10_000)))) is True
    assert Solution().isValidBST(chain(list(range(10_000, 0, -1)), "left")) is True
    values = list(range(10_000))
    values[-1] = -1
    assert Solution().isValidBST(chain(values)) is False


def test_deterministic_trees_against_ancestor_bounds():
    from random import Random

    def valid(node, lower, upper):
        if node is None:
            return True
        return (lower < node.val < upper
                and valid(node.left, lower, node.val)
                and valid(node.right, node.val, upper))

    rng = Random(98)
    for count in range(1, 80):
        root = random_tree(rng, count, -20, 20)
        expected = valid(root, float("-inf"), float("inf"))
        assert Solution().isValidBST(root) is expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
