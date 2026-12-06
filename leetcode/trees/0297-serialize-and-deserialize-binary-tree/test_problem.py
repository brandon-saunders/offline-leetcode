from collections import deque
import random

import pytest
from pytest import param

from problem import TreeNode, Codec
from testinfo import Described, check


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
    param([1,2,3,None,None,4,5], id="example-1"),
    param([], id="example-2-empty"),
    param([0], id="zero-value"),
    param([-1000,1000,-1000], id="negatives-and-extremes"),
    param([1,1,None,None,1], id="duplicate-values"),
    param([1,None,1,1], id="missing-left-child"),
    param([1,23], id="multi-digit-1-23"),
    param([12,3], id="multi-digit-12-3"),
])
def test_round_trip_without_format_assumptions(values):
    """Examples and edge cases: round trips for the two LeetCode examples plus zero, negative, duplicate,
    one-sided, and multi-digit trees. serialize must return a str, and the original tree is wiped
    before deserialize runs, so the decoder must rebuild everything from the string."""
    root = build(values)
    expected = shape(root)
    encoded = check_serialize(lambda: Codec(), root)
    # Destroy the original to rule out returning a cached input tree.
    for node in nodes(root):
        node.val = 999
        node.left = node.right = None
    check_deserialize(lambda: Codec(), encoded, expected)


def check_serialize(make_codec, root):
    def valid(encoded):
        assert isinstance(encoded, str), f"serialize returned {type(encoded).__name__}, not a str"
        return True

    return check(lambda: make_codec().serialize(root), Described("a str that deserialize turns back into this tree"),
                 inputs={"root": root}, valid=valid)


def check_deserialize(make_codec, data, expected):
    return check(lambda: make_codec().deserialize(data), expected, inputs={"data": data},
                 valid=lambda decoded: shape(decoded) == expected)


def test_multiple_trees_and_independent_decoders():
    """Brute-force check: one Codec serializes 80 random trees of 0-79 nodes (seed 297) with values in
    [-1000, 1000]. Each string is decoded in reverse order by a new Codec, then re-encoded and decoded again."""
    rng = random.Random(297)
    codecs = {}

    def encoder():
        # One Codec object serializes every tree; it is created on first use, inside check
        if "encoder" not in codecs:
            codecs["encoder"] = Codec()
        return codecs["encoder"]

    def new_decoder():
        codecs["decoder"] = Codec()
        return codecs["decoder"]

    records = []
    for size in range(80):
        root = random_tree(rng,size,lambda _: rng.randint(-1000,1000))
        expected = shape(root)
        records.append((check_serialize(encoder, root),expected))
    for encoded,expected in reversed(records):
        decoded = check_deserialize(new_decoder, encoded, expected)
        reencoded = check_serialize(lambda: codecs["decoder"], decoded)
        check_deserialize(lambda: Codec(), reencoded, expected)


def test_maximum_depth():
    """Performance: a right-only chain of 10,000 nodes with values cycling through [-1000, 1000]."""
    root = TreeNode(-1000)
    node = root
    for i in range(1,10000):
        node.right = TreeNode(i % 2001 - 1000)
        node = node.right
    expected = shape(root)
    encoded = check_serialize(lambda: Codec(), root)
    check_deserialize(lambda: Codec(), encoded, expected)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
