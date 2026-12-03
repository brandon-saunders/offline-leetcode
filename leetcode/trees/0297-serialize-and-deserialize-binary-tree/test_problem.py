from collections import deque
import random

import pytest

from problem import TreeNode, Codec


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


@pytest.mark.parametrize("values", [
    [1,2,3,None,None,4,5], [], [0], [-1000,1000,-1000],
    [1,1,None,None,1], [1,None,1,1], [1,23], [12,3],
])
def test_round_trip_without_format_assumptions(values):
    root = build(values)
    expected = shape(root)
    encoded = Codec().serialize(root)
    assert isinstance(encoded,str)
    # Destroy the original to rule out returning a cached input tree.
    for node in nodes(root):
        node.val = 999
        node.left = node.right = None
    decoded = Codec().deserialize(encoded)
    assert shape(decoded) == expected


def test_multiple_trees_and_independent_decoders():
    rng = random.Random(297)
    encoder = Codec()
    records = []
    for size in range(80):
        root = random_tree(rng,size,lambda _: rng.randint(-1000,1000))
        expected = shape(root)
        records.append((encoder.serialize(root),expected))
    for encoded,expected in reversed(records):
        decoder = Codec()
        decoded = decoder.deserialize(encoded)
        assert shape(decoded) == expected
        assert shape(Codec().deserialize(decoder.serialize(decoded))) == expected


def test_maximum_depth():
    root = TreeNode(-1000)
    node = root
    for i in range(1,10000):
        node.right = TreeNode(i % 2001 - 1000)
        node = node.right
    expected = shape(root)
    encoded = Codec().serialize(root)
    assert isinstance(encoded,str)
    assert shape(Codec().deserialize(encoded)) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
