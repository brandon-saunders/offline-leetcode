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


@pytest.mark.parametrize("p, q, expected", [
    param([1, 2, 3], [1, 2, 3], True, id="example-1"),
    param([1, 2], [1, None, 2], False, id="example-2"),
    param([1, 2, 1], [1, 1, 2], False, id="example-3"),
    param([], [], True, id="both-empty"),
    param([], [0], False, id="p-empty"),
    param([0], [], False, id="q-empty"),
    param([1, 1, None, 1], [1, None, 1, None, 1], False, id="mirrored-chains"),
    param([-10_000, None, 10_000], [-10_000, None, 10_000], True, id="extreme-values"),
    param([1, 2, 3, None, 4], [1, 2, 3, 4], False, id="grandchild-side-differs"),
])
def test_examples_and_structure(p, q, expected):
    """Examples and edge cases: the three LeetCode examples plus empty trees, one empty side, mirrored
    chains with equal values, the value limits, and a grandchild on a different side."""
    check_same(Solution(), tree(p), tree(q), expected)


def check_same(solver, p, q, expected):
    check(lambda: solver.isSameTree(p, q), expected, inputs={"p": p, "q": q})


def test_maximum_size_and_deep_mismatch():
    """Edge cases: two 100-node right chains of 7s (identical), a tree compared with itself, and then
    the same chains after the last node of the second is changed to 8."""
    first = chain([7] * 100)
    second = chain([7] * 100)
    solver = Solution()
    check_same(solver, first, second, True)
    check_same(solver, first, first, True)
    last = second
    while last.right is not None:
        last = last.right
    last.val = 8
    check_same(solver, first, second, False)


def test_small_trees_pairwise():
    """Brute-force check: every ordered pair of 9 small shapes (empty, single nodes 0 and 1, and
    2-3 node trees with 0s and 1s), expected True only when the level-order arrays are equal."""
    shapes = [[], [0], [1], [1, 0], [1, None, 0], [1, 0, 0],
              [1, 0, 1], [1, 1, 0], [1, 0, None, None, 1]]
    for a in shapes:
        for b in shapes:
            check_same(Solution(), tree(a), tree(b), a == b)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
