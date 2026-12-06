from collections import deque
import random

import pytest
from pytest import param

from problem import TreeNode, Solution
from testinfo import check


def build(values):
    if not values:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    index = 1
    while queue and index < len(values):
        node = queue.popleft()
        for side in ("left", "right"):
            if index < len(values):
                value = values[index]
                index += 1
                if value is not None:
                    child = TreeNode(value)
                    setattr(node, side, child)
                    queue.append(child)
    return root


def shape(root):
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(None if node is None else node.val)
        if node is not None:
            queue.extend((node.left, node.right))
    while result and result[-1] is None:
        result.pop()
    return result


def random_tree(rng, count, values):
    if count == 0:
        return None
    made = [TreeNode(values(i)) for i in range(count)]
    slots = [(made[0], "left"), (made[0], "right")]
    for child in made[1:]:
        index = rng.randrange(len(slots))
        parent, side = slots.pop(index)
        setattr(parent, side, child)
        slots.extend(((child, "left"), (child, "right")))
    return made[0]


@pytest.mark.parametrize("values, expected", [
    param([4,2,7,1,3,6,9], [4,7,2,9,6,3,1], id="example-1"),
    param([2,1,3], [2,3,1], id="example-2"),
    param([], [], id="example-3-empty"),
    param([0], [0], id="single-node"),
    param([1,2,None,3], [1,None,2,None,3], id="left-chain"),
    param([-100,100,-100,None,0], [-100,-100,100,None,None,0], id="negatives-and-missing-child"),
])
def test_examples_and_shapes(values, expected):
    """Examples and edge cases: the three LeetCode examples plus a single node, a left-only chain, and a
    tree with a missing child. The result's level-order list must match the mirrored tree."""
    root = build(values)
    check(lambda: Solution().invertTree(root), expected, inputs={"root": root},
          valid=lambda result: shape(result) == expected)


def mirrored_shape(root):
    # Level-order list of the mirror image: visit right children before left ones
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(None if node is None else node.val)
        if node is not None:
            queue.extend((node.right, node.left))
    while result and result[-1] is None:
        result.pop()
    return result


def test_reflection_on_random_trees():
    """Brute-force check: random trees of 0-100 nodes (seed 226), compared against a recursive mirror
    built before the call, where each node's left becomes its right and vice versa."""
    rng = random.Random(226)
    for count in range(101):
        root = random_tree(rng, count, lambda _: rng.randint(-100,100))
        def reflected(node):
            if node is None:
                return None
            return (node.val, reflected(node.right), reflected(node.left))
        expected = reflected(root)
        def structure(node):
            return None if node is None else (node.val, structure(node.left), structure(node.right))
        check(lambda: Solution().invertTree(root), mirrored_shape(root), inputs={"root": root},
              valid=lambda result: structure(result) == expected)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
