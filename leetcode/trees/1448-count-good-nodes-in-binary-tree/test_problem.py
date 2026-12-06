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


@pytest.mark.parametrize("values,expected", [
    param([3,1,4,3,None,1,5],4, id="example-1"),
    param([3,3,None,4,2],3, id="example-2"),
    param([1],1, id="example-3"),
    param([-10000,-10000,-9999],3, id="all-negative"),
    param([3,100,4,1,None,3,5],4, id="max-is-per-path"),
    param([5,4,None,4,None,4],1, id="equal-to-parent-not-root"),
    param([0,0,0,0,0],5, id="all-equal"),
])
def test_examples_and_path_maximum(values, expected):
    """Examples and edge cases: the three LeetCode examples plus all-negative values, a large value on
    one branch only, chains of equal values, and an all-zero tree. Each case also checks a fresh [-1]
    tree on the same Solution, which must return 1."""
    root = build(values)
    solution = Solution()
    check_answer(solution, root, expected)
    check_answer(solution, build([-1]), 1)


def check_answer(solver, root, expected):
    check(lambda: solver.goodNodes(root), expected, inputs={"root": root})


def test_explicit_path_oracle():
    """Brute-force check: random trees of 1-99 nodes (seed 1448) with values in [-5, 5], compared against
    storing each node's full root path and checking that no value on it is larger."""
    rng = random.Random(1448)
    for size in range(1,100):
        root = random_tree(rng,size,lambda _: rng.randint(-5,5))
        expected = 0
        stack = [(root,[])]
        while stack:
            node,path = stack.pop()
            expected += all(value <= node.val for value in path)
            for child in (node.left,node.right):
                if child is not None:
                    stack.append((child,path+[node.val]))
        check_answer(Solution(), root, expected)


def test_maximum_depth_and_equal_values():
    """Performance: a right-only chain of 100,000 nodes, all -10,000; every node is good, so the answer is
    100,000."""
    root = TreeNode(-10000)
    node = root
    for _ in range(99999):
        node.right = TreeNode(-10000)
        node = node.right
    check_answer(Solution(), root, 100000)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
