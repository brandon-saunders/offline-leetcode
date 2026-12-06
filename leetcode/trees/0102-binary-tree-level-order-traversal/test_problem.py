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
    param([3, 9, 20, None, None, 15, 7], [[3], [9, 20], [15, 7]], id="example-1"),
    param([1], [[1]], id="example-2"),
    param([], [], id="example-3"),
    param([1, 2, 3, None, 4, 5], [[1], [2, 3], [4, 5]], id="gaps-in-last-level"),
    param([0, -1000, 1000, -1000, None, None, 1000], [[0], [-1000, 1000], [-1000, 1000]], id="extreme-values-with-gaps"),
])
def test_examples_and_sparse_levels(values, expected):
    """Examples and edge cases: the three LeetCode examples (including the empty tree) plus levels with
    missing children and the value limits."""
    check_answer(Solution(), tree(values), expected)


def check_answer(solver, root, expected):
    check(lambda: solver.levelOrder(root), expected, inputs={"root": root})


def test_maximum_width_and_depth():
    """Edge cases: a 2,000-node complete tree (widest levels, last level partly filled) and a
    2,000-node left chain of zeros (2,000 levels of one node each)."""
    values = [i - 1000 for i in range(2000)]
    expected = []
    start, width = 0, 1
    while start < len(values):
        expected.append(values[start:start + width])
        start += width
        width *= 2
    check_answer(Solution(), tree(values), expected)
    check_answer(Solution(), chain([0] * 2000, "left"), [[0]] * 2000)


def test_seeded_shapes():
    """Brute-force check: 80 random trees of 0-79 nodes (seed 102), compared against a DFS that appends
    each value to the list for its depth."""
    from random import Random

    rng = Random(102)
    solver = Solution()
    for count in range(80):
        root = random_tree(rng, count, -1000, 1000)
        check_answer(solver, root, depth_groups(root))


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
