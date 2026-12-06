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
    param([5, 1, 7, None, None, 4, 8], False, id="deep-right-subtree-too-small", marks=hint("4 is a valid left child of 7, but it sits in the root's right subtree and is smaller than 5.")),
    param([5, 3, 8, 1, 6], False, id="deep-left-subtree-too-large", marks=hint("6 is a valid right child of 3, but it sits in the root's left subtree and is larger than 5.")),
    param([2, 2, 3], False, id="equal-left-child", marks=hint("Equal keys are not allowed: a left child equal to its parent makes the tree invalid.")),
    param([2, 1, 2], False, id="equal-right-child", marks=hint("Equal keys are not allowed: a right child equal to its parent makes the tree invalid.")),
    param([0, -(2**31), 2**31 - 1], True, id="extreme-values", marks=hint("Children hold the 32-bit min and max. Sentinel bounds of -2**31 or 2**31 - 1 with strict comparisons reject them.")),
    param([-(2**31)], True, id="single-min-value", marks=hint("A single node is always valid, even when its value equals the 32-bit minimum.")),
    param([2**31 - 1], True, id="single-max-value", marks=hint("A single node is always valid, even when its value equals the 32-bit maximum.")),
    param([0, -1, 1, None, None, 0, 2], False, id="deep-duplicate-of-root", marks=hint("The 0 under 1 is in the root's right subtree and equals the root, so the tree is invalid.")),
])
def test_examples_and_ordering(values, expected):
    """Examples and edge cases: the two LeetCode examples plus violations deeper than one level,
    equal keys, and values at the 32-bit limits.

    - Comparing each node only with its direct children misses the deep cases. Pass (low, high) bounds down from the ancestors, or check that an inorder traversal is strictly increasing.
    - Use strict comparisons: a value equal to a bound or to the previous inorder value is invalid.
    - Use None or float('-inf') / float('inf') for open bounds. Integer sentinels at -2**31 or 2**31 - 1 reject valid nodes holding those values.
    """
    assert Solution().isValidBST(tree(values)) is expected


def test_solution_can_be_reused():
    """Edge case: one Solution object checks [10,5,20], then [0,-1,1], then [0,0] in turn
    (True, True, False).

    - If you keep the previous inorder value on self (self.prev), reset it at the start of every isValidBST call. Otherwise 20 from the first tree makes 0 look out of order.
    - Prefer a local variable or a nested helper so no state leaks between calls.
    """
    solver = Solution()
    assert solver.isValidBST(tree([10, 5, 20])) is True
    assert solver.isValidBST(tree([0, -1, 1])) is True
    assert solver.isValidBST(tree([0, 0])) is False


def test_maximum_chain():
    """Performance: 10,000-node chains: increasing to the right (valid), decreasing to the left (valid),
    and a right chain whose last node is -1 (invalid).

    - The tree is 10,000 levels deep. An O(n) traversal passes; rebuilding or rescanning subtrees at every node (for example, computing subtree min/max from scratch) is O(n^2).
    - The -1 at the bottom is smaller than every ancestor. Bounds or inorder order must carry all the way down, not stop after a few levels.
    """
    assert Solution().isValidBST(chain(list(range(10_000)))) is True
    assert Solution().isValidBST(chain(list(range(10_000, 0, -1)), "left")) is True
    values = list(range(10_000))
    values[-1] = -1
    assert Solution().isValidBST(chain(values)) is False


def test_deterministic_trees_against_ancestor_bounds():
    """Brute-force check: 79 random trees of 1-79 nodes with values -20 to 20 (seed 98), compared
    against a recursive check that every node lies strictly between its ancestor bounds.

    - The small value range produces many duplicates; any equal pair along an ancestor path must make the tree invalid.
    - When going left, the new upper bound is the node's value; when going right, the new lower bound is the node's value. Keep the other bound from the parent.
    - Return False as soon as one subtree fails. Combining results with `or` instead of `and` accepts invalid trees.
    """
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
