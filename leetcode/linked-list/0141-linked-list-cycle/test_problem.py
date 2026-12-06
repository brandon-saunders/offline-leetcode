import pytest
from pytest import param

from problem import ListNode, Solution

hint = pytest.mark.hint


def check_case(values, pos):
    nodes = [ListNode(value) for value in values]
    for node, following in zip(nodes, nodes[1:]):
        node.next = following
    if nodes and pos >= 0:
        nodes[-1].next = nodes[pos]
    head = nodes[0] if nodes else None
    assert Solution().hasCycle(head) is (pos >= 0), f"length={len(values)}, pos={pos}"


@pytest.mark.parametrize('values, pos', [
    param([3, 2, 0, -4], 1, id="example-1"),
    param([1, 2], 0, id="example-2"),
    param([1], -1, id="example-3"),
    param([], -1, id="empty", marks=hint("head is None, so there is no cycle; do not read head.next.")),
    param([1], 0, id="single-node-self-loop", marks=hint("One node whose next points to itself is a cycle.")),
    param([1, 1], -1, id="equal-values-no-cycle", marks=hint("Repeated values are not a cycle; compare nodes with `is`, not values.")),
    param([-100000, 100000], -1, id="two-nodes-no-cycle", marks=hint("Two nodes ending in None: fast reaches None after one step, so check fast and fast.next before moving.")),
    param([0, 0, 0, 0], 3, id="tail-self-loop", marks=hint("The tail points to itself, so the cycle has length 1 and starts at the last node.")),
])
def test_examples_and_boundaries(values, pos):
    """Examples and edge cases: the three LeetCode examples plus an empty list, self-loops, and lists
    with repeated values but no cycle.

    - Loop while fast and fast.next are not None. Reading fast.next.next without that check raises AttributeError on lists that end.
    - Compare nodes by identity (slow is fast). Equal values in different nodes do not mean a cycle.
    - Return a real bool; the test checks with `is`.
    """
    check_case(values, pos)


def test_all_small_shapes():
    """Brute-force check: every length 1-34 with every pos from -1 (no cycle) to length - 1, all
    values 5. The Message line shows the length and pos.

    - All values are equal, so a seen-values set reports a cycle on every list longer than 1. Track node objects, not values.
    - Move slow one step and fast two steps, then compare. Comparing before the first move returns True at the head.
    - Odd and even lengths end the fast pointer on different nodes. Both must stop cleanly at None.
    """
    for length in range(1, 35):
        for pos in range(-1, length):
            check_case([5] * length, pos)


@pytest.mark.parametrize('pos', [-1, 0, 1, 5000, 9999])
def test_maximum_length(pos):
    """Performance: a 10,000-node list with no cycle, or with the tail linked back to index 0, 1, 5,000, or 9,999.

    - Checking each new node against a list of visited nodes is O(n^2). Use Floyd's slow and fast pointers, or a set of nodes, for O(n).
    - With pos = 0 the cycle is the whole list, so slow and fast need up to 10,000 steps to meet. Do not cap the loop at a fixed count.
    """
    check_case([i % 3 for i in range(10000)], pos)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
