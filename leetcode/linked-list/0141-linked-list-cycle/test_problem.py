import pytest
from pytest import param

from problem import ListNode, Solution
from testinfo import check


def check_case(values, pos):
    nodes = [ListNode(value) for value in values]
    for node, following in zip(nodes, nodes[1:]):
        node.next = following
    if nodes and pos >= 0:
        nodes[-1].next = nodes[pos]
    head = nodes[0] if nodes else None
    check(lambda: Solution().hasCycle(head), pos >= 0, inputs={"head": head})


@pytest.mark.parametrize('values, pos', [
    param([3, 2, 0, -4], 1, id="example-1"),
    param([1, 2], 0, id="example-2"),
    param([1], -1, id="example-3"),
    param([], -1, id="empty"),
    param([1], 0, id="single-node-self-loop"),
    param([1, 1], -1, id="equal-values-no-cycle"),
    param([-100000, 100000], -1, id="two-nodes-no-cycle"),
    param([0, 0, 0, 0], 3, id="tail-self-loop"),
])
def test_examples_and_boundaries(values, pos):
    """Examples and edge cases: the three LeetCode examples plus an empty list, self-loops, and lists
    with repeated values but no cycle."""
    check_case(values, pos)


def test_all_small_shapes():
    """Brute-force check: every length 1-34 with every pos from -1 (no cycle) to length - 1, all
    values 5."""
    for length in range(1, 35):
        for pos in range(-1, length):
            check_case([5] * length, pos)


@pytest.mark.parametrize('pos', [-1, 0, 1, 5000, 9999])
def test_maximum_length(pos):
    """Performance: a 10,000-node list with no cycle, or with the tail linked back to index 0, 1, 5,000, or 9,999."""
    check_case([i % 3 for i in range(10000)], pos)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
