from collections import deque
import random

import pytest
from pytest import param

from problem import TreeNode, Codec

hint = pytest.mark.hint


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
    param([0], id="zero-value", marks=hint("0 is falsy. A check like `if token` or `if node.val` treats it as missing.")),
    param([-1000,1000,-1000], id="negatives-and-extremes",
          marks=hint("Negative values: parsing with isdigit() or splitting on '-' breaks them.")),
    param([1,1,None,None,1], id="duplicate-values",
          marks=hint("All values are 1, so the shape must come from null markers, not from the values.")),
    param([1,None,1,1], id="missing-left-child",
          marks=hint("The root has only a right child. Without a marker for the missing left child, it decodes on the wrong side.")),
    param([1,23], id="multi-digit-1-23",
          marks=hint("Needs a separator between values. Without one, [1,23] and [12,3] both encode to '123'.")),
    param([12,3], id="multi-digit-12-3",
          marks=hint("Needs a separator between values. Without one, [12,3] and [1,23] both encode to '123'.")),
])
def test_round_trip_without_format_assumptions(values):
    """Examples and edge cases: round trips for the two LeetCode examples plus zero, negative, duplicate,
    one-sided, and multi-digit trees. serialize must return a str, and the original tree is wiped
    before deserialize runs, so the decoder must rebuild everything from the string.

    - Returning the stored root (self.root = root) instead of parsing the string fails here because the original nodes are overwritten.
    - Emit a marker (for example "#") for every missing child, not just at the end, so one-sided nodes decode on the correct side.
    - Put a delimiter between tokens and parse with int(), which handles the minus sign.
    - The empty tree must encode to a string and decode back to None.
    """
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
    """Brute-force check: one Codec serializes 80 random trees of 0-79 nodes (seed 297) with values in
    [-1000, 1000]. Each string is decoded in reverse order by a new Codec, then re-encoded and decoded again.

    - Any state kept on the Codec (a saved root, a token index, a class-level list) breaks when a different instance decodes the string or when strings are decoded out of order.
    - A token index or iterator must be local to each deserialize call, starting at 0 every time.
    - The decoded tree must serialize again to an equivalent string. Check that deserialize builds real TreeNode objects with left and right set.
    """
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
    """Performance: a right-only chain of 10,000 nodes with values cycling through [-1000, 1000].

    - Array encodings that reserve slot 2i+1 / 2i+2 for every position grow to about 2^10000 slots on a chain. Emit markers only for children of real nodes.
    - Recursive preorder goes 10,000 deep and relies on the raised recursion limit; a BFS with a deque does not recurse.
    - Build the string with a list and "".join(); popping from the front of a list in deserialize is O(n) per pop, so use a deque or an index.
    """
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
