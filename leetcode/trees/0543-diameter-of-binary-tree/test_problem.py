from collections import deque
import random

import pytest

from problem import TreeNode, Solution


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
    ([1,2,3,4,5],3), ([1,2],1), ([0],0),
    ([1,2,None,3,4,5,None,None,6],4),
    ([-100,100,-100],2),
])
def test_examples_and_nonroot_diameter(values, expected):
    root = build(values)
    solution = Solution()
    assert solution.diameterOfBinaryTree(root) == expected
    assert solution.diameterOfBinaryTree(build([1])) == 0


def test_against_pairwise_distances():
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
        assert Solution().diameterOfBinaryTree(root) == expected


def test_maximum_chain():
    root = TreeNode(0)
    node = root
    for _ in range(9999):
        node.right = TreeNode(0)
        node = node.right
    assert Solution().diameterOfBinaryTree(root) == 9999


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
