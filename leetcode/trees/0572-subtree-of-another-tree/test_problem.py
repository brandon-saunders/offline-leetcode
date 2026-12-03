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


@pytest.mark.parametrize("values,target,expected", [
    ([3,4,5,1,2],[4,1,2],True),
    ([3,4,5,1,2,None,None,None,None,0],[4,1,2],False),
    ([1],[1],True), ([1,1],[1,1],True),
    ([1,2],[1,None,2],False), ([12],[2],False),
    ([1,1,None,1,2],[1,1,2],True),
    ([-10000,10000],[-10000,10000],True),
    ([1,2],[1],False),
])
def test_examples_and_structural_mismatches(values, target, expected):
    root,sub = build(values),build(target)
    assert Solution().isSubtree(root,sub) is expected


def test_against_nested_tuple_oracle():
    rng = random.Random(572)
    def frozen(node):
        return None if node is None else (node.val,frozen(node.left),frozen(node.right))
    for _ in range(150):
        root = random_tree(rng,rng.randint(1,40),lambda _: rng.randint(0,2))
        sub = random_tree(rng,rng.randint(1,10),lambda _: rng.randint(0,2))
        expected = any(frozen(n) == frozen(sub) for n in nodes(root))
        assert Solution().isSubtree(root,sub) is expected


def test_deep_repeated_values():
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
    assert Solution().isSubtree(root,target) is True
    node.val = 1
    assert Solution().isSubtree(root,target) is False


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
