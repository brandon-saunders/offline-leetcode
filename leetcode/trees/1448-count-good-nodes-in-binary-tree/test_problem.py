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
    ([3,1,4,3,None,1,5],4), ([3,3,None,4,2],3), ([1],1),
    ([-10000,-10000,-9999],3), ([3,100,4,1,None,3,5],4),
    ([5,4,None,4,None,4],1), ([0,0,0,0,0],5),
])
def test_examples_and_path_maximum(values, expected):
    root = build(values)
    solution = Solution()
    assert solution.goodNodes(root) == expected
    assert solution.goodNodes(build([-1])) == 1


def test_explicit_path_oracle():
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
        assert Solution().goodNodes(root) == expected


def test_maximum_depth_and_equal_values():
    root = TreeNode(-10000)
    node = root
    for _ in range(99999):
        node.right = TreeNode(-10000)
        node = node.right
    assert Solution().goodNodes(root) == 100000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
