from collections import deque

import pytest
from pytest import param

from problem import TreeNode, Solution

hint = pytest.mark.hint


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
    param([], [], True, id="both-empty", marks=hint("Two empty trees are identical.")),
    param([], [0], False, id="p-empty", marks=hint("An empty tree differs from a one-node tree, even when that node's value is 0.")),
    param([0], [], False, id="q-empty", marks=hint("Same as p-empty with the sides flipped; check None on both arguments, not only the first.")),
    param([1, 1, None, 1], [1, None, 1, None, 1], False, id="mirrored-chains", marks=hint("Both trees hold 1, 1, 1 in the same visit order, but one chain goes left and the other right.")),
    param([-10_000, None, 10_000], [-10_000, None, 10_000], True, id="extreme-values", marks=hint("Identical trees with the value limits -10^4 and 10^4.")),
    param([1, 2, 3, None, 4], [1, 2, 3, 4], False, id="grandchild-side-differs", marks=hint("The 4 is the right child of 2 in p and the left child of 2 in q.")),
])
def test_examples_and_structure(p, q, expected):
    """Examples and edge cases: the three LeetCode examples plus empty trees, one empty side, mirrored
    chains with equal values, the value limits, and a grandchild on a different side.

    - Handle None first: both None is True, exactly one None is False. Do this before reading .val.
    - Compare left with left and right with right. Comparing traversal value lists without None markers treats mirrored shapes as equal.
    - Return a real bool (True or False). The test checks with `is`, so returning None or a node fails.
    """
    assert Solution().isSameTree(tree(p), tree(q)) is expected


def test_maximum_size_and_deep_mismatch():
    """Edge cases: two 100-node right chains of 7s (identical), a tree compared with itself, and then
    the same chains after the last node of the second is changed to 8.

    - The only difference is at depth 100. Keep comparing until both trees run out, and combine the results with `and`.
    - Only a value differs here, not the shape. Check p.val != q.val at every pair of nodes, not only at the roots.
    """
    first = chain([7] * 100)
    second = chain([7] * 100)
    solver = Solution()
    assert solver.isSameTree(first, second) is True
    assert solver.isSameTree(first, first) is True
    last = second
    while last.right is not None:
        last = last.right
    last.val = 8
    assert solver.isSameTree(first, second) is False


def test_small_trees_pairwise():
    """Brute-force check: every ordered pair of 9 small shapes (empty, single nodes 0 and 1, and
    2-3 node trees with 0s and 1s), expected True only when the level-order arrays are equal.
    The Message line shows the two arrays.

    - Pairs like [1, 0] and [1, None, 0] differ only in which side holds the child.
    - Value 0 is falsy. Test nodes with `is None`, not `if not node.val`.
    """
    shapes = [[], [0], [1], [1, 0], [1, None, 0], [1, 0, 0],
              [1, 0, 1], [1, 1, 0], [1, 0, None, None, 1]]
    for a in shapes:
        for b in shapes:
            assert Solution().isSameTree(tree(a), tree(b)) is (a == b), repr((a, b))


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
