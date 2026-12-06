from itertools import product

import pytest
from pytest import param

from problem import Node, Solution
from testinfo import check


def check_copy(pairs):
    originals = [Node(value) for value, _ in pairs]
    for i, node in enumerate(originals):
        node.next = originals[i + 1] if i + 1 < len(originals) else None
        target = pairs[i][1]
        node.random = originals[target] if target is not None else None
    saved = [(node.val, node.next, node.random) for node in originals]
    head = originals[0] if originals else None

    def valid(result):
        copies = []
        for index, (value, _) in enumerate(pairs):
            assert isinstance(result, Node), f"node {index} of the copy is missing or not a Node"
            assert result.val == value, f"node {index} of the copy has val {result.val}, not {value}"
            assert result not in originals, f"node {index} of the copy is an original node, not a new one"
            assert result not in copies, f"node {index} of the copy appears earlier in the copy (cycle)"
            copies.append(result)
            result = result.next
        assert result is None, "the copy has extra nodes after the last one"
        for index, (copied, (_, target)) in enumerate(zip(copies, pairs, strict=True)):
            assert copied.random is (copies[target] if target is not None else None), \
                f"node {index} of the copy has random pointing to the wrong node (expected index {target})"
        for index, (node, (value, following, random)) in enumerate(zip(originals, saved, strict=True)):
            assert node.val == value, f"original node {index} had its val changed"
            assert node.next is following, f"original node {index} had its next pointer changed"
            assert node.random is random, f"original node {index} had its random pointer changed"
        return True

    check(lambda: Solution().copyRandomList(head), [[value, target] for value, target in pairs],
          inputs={"head": head}, valid=valid, note="new nodes; the original list must be unchanged")


@pytest.mark.parametrize('pairs', [
    param([(7, None), (13, 0), (11, 4), (10, 2), (1, 0)], id="example-1"),
    param([(1, 1), (2, 1)], id="example-2"),
    param([(3, None), (3, 0), (3, None)], id="example-3"),
    param([], id="empty"),
    param([(0, None)], id="single-node-no-random"),
    param([(0, 0)], id="single-node-self-random"),
    param([(-10000, 1), (10000, 0)], id="randoms-cross"),
])
def test_examples_and_boundaries(pairs):
    """Examples and edge cases: the three LeetCode examples plus an empty list, one node with and
    without a self-random, and two nodes whose randoms point at each other. The originals must be left unchanged."""
    check_copy(pairs)


def test_all_short_random_graphs():
    """Brute-force check: every list of length 1-4 with every choice of random target (None or any
    index) for each node, all values 7."""
    for length in range(1, 5):
        for targets in product([None, *range(length)], repeat=length):
            check_copy([(7, target) for target in targets])


def test_maximum_length():
    """Performance: 1,000 nodes where node i's random points to node (i + 499) % 1000, so most randoms
    point forward."""
    check_copy([(i - 500, (i + 499) % 1000) for i in range(1000)])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
