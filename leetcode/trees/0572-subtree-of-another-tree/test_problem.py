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


def nodes(root):
    result = []
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        result.append(node)
        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)
    return result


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


@pytest.mark.parametrize("values,target,expected", [
    param([3,4,5,1,2],[4,1,2],True, id="example-1"),
    param([3,4,5,1,2,None,None,None,None,0],[4,1,2],False, id="example-2"),
    param([1],[1],True, id="single-node-match"),
    param([1,1],[1,1],True, id="whole-tree-match"),
    param([1,2],[1,None,2],False, id="same-values-other-side"),
    param([12],[2],False, id="digit-inside-number"),
    param([1,1,None,1,2],[1,1,2],True, id="match-after-false-start"),
    param([-10000,10000],[-10000,10000],True, id="extreme-values"),
    param([1,2],[1],False, id="extra-descendant"),
])
def test_examples_and_structural_mismatches(values, target, expected):
    """Examples and edge cases: the two LeetCode examples plus whole-tree matches, mirrored children,
    a value that appears inside a longer number, and partial matches that have extra descendants.
    The result must be the bool True or False (checked with `is`)."""
    root,sub = build(values),build(target)
    check_subtree(root, sub, expected)


def check_subtree(root, sub, expected):
    check(lambda: Solution().isSubtree(root, sub), expected, inputs={"root": root, "subRoot": sub})


def test_against_nested_tuple_oracle():
    """Brute-force check: 150 random pairs (seed 572) of a 1-40 node root and a 1-10 node subRoot, values
    in [0, 2], compared against freezing every subtree of root into nested tuples and checking equality."""
    rng = random.Random(572)
    def frozen(node):
        return None if node is None else (node.val,frozen(node.left),frozen(node.right))
    for _ in range(150):
        root = random_tree(rng,rng.randint(1,40),lambda _: rng.randint(0,2))
        sub = random_tree(rng,rng.randint(1,10),lambda _: rng.randint(0,2))
        expected = any(frozen(n) == frozen(sub) for n in nodes(root))
        check_subtree(root, sub, expected)


def test_deep_repeated_values():
    """Performance: root is a left-only chain of 2,000 zeros and subRoot a chain of 1,000 zeros (True), then
    subRoot's bottom value changes to 1 (False)."""
    root = TreeNode(0)
    node = root
    for _ in range(1999):
        node.left = TreeNode(0)
        node = node.left
    target = TreeNode(0)
    node = target
    for _ in range(999):
        node.left = TreeNode(0)
        node = node.left
    check_subtree(root, target, True)
    node.val = 1
    check_subtree(root, target, False)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
