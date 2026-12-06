from itertools import product

import pytest
from pytest import param

from problem import Node, Solution

hint = pytest.mark.hint


def check_copy(pairs):
    originals = [Node(value) for value, _ in pairs]
    for i, node in enumerate(originals):
        node.next = originals[i + 1] if i + 1 < len(originals) else None
        target = pairs[i][1]
        node.random = originals[target] if target is not None else None
    saved = [(node.val, node.next, node.random) for node in originals]
    result = Solution().copyRandomList(originals[0] if originals else None)
    copies = []
    for value, _ in pairs:
        assert isinstance(result, Node)
        assert result.val == value
        assert result not in originals
        assert result not in copies
        copies.append(result)
        result = result.next
    assert result is None
    for copied, (_, target) in zip(copies, pairs, strict=True):
        assert copied.random is (copies[target] if target is not None else None)
    for node, (value, following, random) in zip(originals, saved, strict=True):
        assert node.val == value
        assert node.next is following
        assert node.random is random


@pytest.mark.parametrize('pairs', [
    param([(7, None), (13, 0), (11, 4), (10, 2), (1, 0)], id="example-1"),
    param([(1, 1), (2, 1)], id="example-2"),
    param([(3, None), (3, 0), (3, None)], id="example-3"),
    param([], id="empty", marks=hint("head is None, so return None.")),
    param([(0, None)], id="single-node-no-random", marks=hint("One node with random = None; the copy's random must also be None.")),
    param([(0, 0)], id="single-node-self-random", marks=hint("The node's random points to itself, so the copy's random must point to the copy, not the original.")),
    param([(-10000, 1), (10000, 0)], id="randoms-cross", marks=hint("Node 0's random points forward to node 1, which is not copied yet when you first reach node 0.")),
])
def test_examples_and_boundaries(pairs):
    """Examples and edge cases: the three LeetCode examples plus an empty list, one node with and
    without a self-random, and two nodes whose randoms point at each other. The originals must be left unchanged.

    - random can point forward to a node not copied yet. Build all copies first (old-to-new map), then set next and random in a second pass.
    - Map None to None. old_to_new[node.random] fails with KeyError when random is None.
    - Every next and random in the copy must point to copied nodes. If you interleave copies into the original list, restore the original next links afterward.
    """
    check_copy(pairs)


def test_all_short_random_graphs():
    """Brute-force check: every list of length 1-4 with every choice of random target (None or any
    index) for each node, all values 7.

    - All values are equal, so map nodes by identity (the node object), not by value.
    - Self-loops and several nodes sharing one random target appear here. Each must point to the single copy of that target.
    - The original list must be unchanged after the call: same val, next, and random on every node.
    """
    for length in range(1, 5):
        for targets in product([None, *range(length)], repeat=length):
            check_copy([(7, target) for target in targets])


def test_maximum_length():
    """Performance: 1,000 nodes where node i's random points to node (i + 499) % 1000, so most randoms
    point forward.

    - Finding each random target by walking from the head is O(n^2). Use a dict from original node to copy, or the interleaving trick, for O(n).
    - A recursive copy that follows random and next goes up to 1,000 calls deep. An iterative two-pass copy is safer.
    """
    check_copy([(i - 500, (i + 499) % 1000) for i in range(1000)])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
