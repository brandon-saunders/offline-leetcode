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


@pytest.mark.parametrize("values, expected", [
    param([2, 1, 3], True, id="example-1"),
    param([5, 1, 4, None, None, 3, 6], False, id="example-2"),
    param([5, 1, 7, None, None, 4, 8], False, id="deep-right-subtree-too-small"),
    param([5, 3, 8, 1, 6], False, id="deep-left-subtree-too-large"),
    param([2, 2, 3], False, id="equal-left-child"),
    param([2, 1, 2], False, id="equal-right-child"),
    param([0, -(2**31), 2**31 - 1], True, id="extreme-values"),
    param([-(2**31)], True, id="single-min-value"),
    param([2**31 - 1], True, id="single-max-value"),
    param([0, -1, 1, None, None, 0, 2], False, id="deep-duplicate-of-root"),
])
def test_examples_and_ordering(values, expected):
    """Examples and edge cases: the two LeetCode examples plus violations deeper than one level,
    equal keys, and values at the 32-bit limits."""
    check_bst(Solution(), tree(values), expected)


def check_bst(solver, root, expected):
    check(lambda: solver.isValidBST(root), expected, inputs={"root": root})


def test_solution_can_be_reused():
    """Edge case: one Solution object checks [10,5,20], then [0,-1,1], then [0,0] in turn
    (True, True, False)."""
    solver = Solution()
    check_bst(solver, tree([10, 5, 20]), True)
    check_bst(solver, tree([0, -1, 1]), True)
    check_bst(solver, tree([0, 0]), False)


def test_maximum_chain():
    """Performance: 10,000-node chains: increasing to the right (valid), decreasing to the left (valid),
    and a right chain whose last node is -1 (invalid)."""
    check_bst(Solution(), chain(list(range(10_000))), True)
    check_bst(Solution(), chain(list(range(10_000, 0, -1)), "left"), True)
    values = list(range(10_000))
    values[-1] = -1
    check_bst(Solution(), chain(values), False)


def test_deterministic_trees_against_ancestor_bounds():
    """Brute-force check: 79 random trees of 1-79 nodes with values -20 to 20 (seed 98), compared
    against a recursive check that every node lies strictly between its ancestor bounds."""
    from random import Random

    def within_bounds(node, lower, upper):
        if node is None:
            return True
        return (lower < node.val < upper
                and within_bounds(node.left, lower, node.val)
                and within_bounds(node.right, node.val, upper))

    rng = Random(98)
    for count in range(1, 80):
        root = random_tree(rng, count, -20, 20)
        expected = within_bounds(root, float("-inf"), float("inf"))
        check_bst(Solution(), root, expected)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
