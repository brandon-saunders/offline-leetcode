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
    param([3, 9, 20, None, None, 15, 7], 3, id="example-1"),
    param([1, None, 2], 2, id="example-2"),
    param([], 0, id="empty"),
    param([0], 1, id="single-node"),
    param([1, 2, 3, 4, None, None, None, 5], 4, id="deep-left-branch"),
    param([-100, 100, -100], 2, id="negative-values"),
])
def test_examples_and_node_count_depth(values, expected):
    """Examples and edge cases: the two LeetCode examples plus an empty tree, a single node, a deep
    left branch next to a shallow right one, and negative values."""
    check_answer(Solution(), tree(values), expected)


def check_answer(solver, root, expected):
    check(lambda: solver.maxDepth(root), expected, inputs={"root": root})


@pytest.mark.parametrize("side", ["left", "right"])
def test_maximum_chain(side):
    """Edge cases: a 10,000-node chain (the size limit) leaning left or right; the depth is 10,000."""
    root = chain([0] * 10_000, side)
    check_answer(Solution(), root, 10_000)


def test_complete_tree():
    """Edge case: a perfect tree of 8,191 nodes (2^13 - 1), which has depth 13."""
    check_answer(Solution(), tree([1] * 8191), 13)


def test_seeded_shapes():
    """Brute-force check: 80 random trees of 0-79 nodes (seed 104), compared against the number of
    levels found by a DFS."""
    from random import Random

    rng = Random(104)
    solver = Solution()
    for count in range(80):
        root = random_tree(rng, count, -100, 100)
        check_answer(solver, root, len(depth_groups(root)))


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
