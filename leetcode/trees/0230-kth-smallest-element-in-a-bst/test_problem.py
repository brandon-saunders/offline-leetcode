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


@pytest.mark.parametrize("values,k,expected", [
    ([3,1,4,None,2],1,1), ([5,3,6,2,4,None,None,1],3,3),
    ([0],1,0), ([2,1,4,None,None,3,5],5,5),
])
def test_examples(values, k, expected):
    root = build(values)
    assert Solution().kthSmallest(root,k) == expected


def test_every_rank_in_seeded_bsts():
    rng = random.Random(230)
    for size in range(1,45):
        values = rng.sample(range(10001), size)
        root = TreeNode(values[0])
        for value in values[1:]:
            node = root
            while True:
                side = "left" if value < node.val else "right"
                child = getattr(node, side)
                if child is None:
                    setattr(node,side,TreeNode(value))
                    break
                node = child
        original = shape(root)
        solution = Solution()
        for rank, value in enumerate(sorted(values),1):
            assert solution.kthSmallest(build(original),rank) == value


def test_maximum_depth():
    root = TreeNode(0)
    node = root
    for value in range(1,10000):
        node.right = TreeNode(value)
        node = node.right
    assert Solution().kthSmallest(root,10000) == 9999


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
