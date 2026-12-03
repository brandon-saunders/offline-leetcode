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
    ([4,2,7,1,3,6,9], [4,7,2,9,6,3,1]),
    ([2,1,3], [2,3,1]), ([], []), ([0], [0]),
    ([1,2,None,3], [1,None,2,None,3]),
    ([-100,100,-100,None,0], [-100,-100,100,None,None,0]),
])
def test_examples_and_shapes(values, expected):
    root = build(values)
    result = Solution().invertTree(root)
    assert shape(result) == expected


def test_reflection_on_random_trees():
    rng = random.Random(226)
    for count in range(101):
        root = random_tree(rng, count, lambda _: rng.randint(-100,100))
        def reflected(node):
            if node is None:
                return None
            return (node.val, reflected(node.right), reflected(node.left))
        expected = reflected(root)
        result = Solution().invertTree(root)
        def structure(node):
            return None if node is None else (node.val, structure(node.left), structure(node.right))
        assert structure(result) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
