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
    param([1,2,3,4,5],3, id="example-1"),
    param([1,2],1, id="example-2"),
    param([0],0, id="single-node"),
    param([1,2,None,3,4,5,None,None,6],4, id="diameter-below-root"),
    param([-100,100,-100],2, id="negative-values"),
])
def test_examples_and_nonroot_diameter(values, expected):
    """Examples and edge cases: the two LeetCode examples, a single node, a tree whose longest path does
    not pass through the root, and negative values. Each case also checks that a fresh one-node tree
    then returns 0 on the same Solution."""
    root = build(values)
    solution = Solution()
    check_answer(solution, root, expected)
    check_answer(solution, build([1]), 0)


def check_answer(solver, root, expected):
    check(lambda: solver.diameterOfBinaryTree(root), expected, inputs={"root": root})


def test_against_pairwise_distances():
    """Brute-force check: random trees of 1-59 nodes (seed 543), compared against a BFS from every node
    that takes the largest distance between any two nodes."""
    rng = random.Random(543)
    for size in range(1,60):
        root = random_tree(rng,size,lambda _: 0)
        adjacency = {n:[] for n in nodes(root)}
        for node in adjacency:
            for child in (node.left,node.right):
                if child is not None:
                    adjacency[node].append(child)
                    adjacency[child].append(node)
        expected = 0
        for start in adjacency:
            queue = deque([(start,None,0)])
            while queue:
                node,parent,distance = queue.popleft()
                expected = max(expected,distance)
                queue.extend((child,node,distance+1) for child in adjacency[node] if child is not parent)
        check_answer(Solution(), root, expected)


def test_maximum_chain():
    """Performance: a right-only chain of 10,000 nodes; the diameter is 9,999 edges."""
    root = TreeNode(0)
    node = root
    for _ in range(9999):
        node.right = TreeNode(0)
        node = node.right
    check_answer(Solution(), root, 9999)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
