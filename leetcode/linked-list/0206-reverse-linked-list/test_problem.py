from itertools import product

import pytest
from pytest import param

from problem import ListNode, Solution

hint = pytest.mark.hint


def assert_reversed(values):
    nodes = [ListNode(value) for value in values]
    for node, following in zip(nodes, nodes[1:]):
        node.next = following
    head = nodes[0] if nodes else None

    current = Solution().reverseList(head)

    for original_node, original_value in zip(reversed(nodes), reversed(values), strict=True):
        assert current is original_node
        assert current.val == original_value
        current = current.next
    assert current is None


@pytest.mark.parametrize(
    "values",
    [
        param([1, 2, 3, 4, 5], id="example-1"),
        param([1, 2], id="example-2"),
        param([], id="example-3"),
        param([0], id="single", marks=hint("One node reversed is itself, and its next must stay None.")),
        param([-5_000, 0, 5_000, 0], id="value-bounds", marks=hint("Values at both limits plus a repeated 0; the result must be the same nodes in reverse.")),
        param([4, 4, 4, 4], id="duplicates", marks=hint("All values equal, so only node identity shows whether the links were reversed.")),
    ],
)
def test_examples_and_boundaries(values):
    """Examples and edge cases: the three LeetCode examples plus a single node, values at the limits,
    and equal values. The test checks that the result is the original nodes in reverse order.

    - Save next before relinking: nxt = curr.next; curr.next = prev; prev = curr; curr = nxt. Overwriting curr.next first loses the rest of the list.
    - Return prev (the old tail) after the loop, not head. For an empty list that is None.
    - Reuse the original nodes. Building new ListNode objects fails the identity check.
    """
    assert_reversed(values)


@pytest.mark.parametrize(
    "values",
    [values for length in range(1, 5) for values in product((-1, 0, 1), repeat=length)],
)
def test_all_short_lists(values):
    """Brute-force check: every list of length 1-4 over the values -1, 0, 1, compared against the
    original nodes in reverse order.

    - The old head becomes the tail and must end with next = None. Starting prev at None handles this.
    - Equal values in different nodes are common here, so the test checks node identity.
    """
    assert_reversed(values)


def test_maximum_length():
    """Performance: a 5,000-node list alternating -5000 and 5000.

    - A recursive reversal goes 5,000 calls deep. If you see RecursionError, switch to the iterative three-pointer loop.
    - Re-walking the list to find each new tail is O(n^2). One pass with three pointers is O(n).
    """
    assert_reversed([-5_000 + 10_000 * (i % 2) for i in range(5_000)])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
