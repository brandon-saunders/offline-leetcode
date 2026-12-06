from itertools import product

import pytest
from pytest import param

from problem import ListNode, Solution
from testinfo import check


def assert_reversed(values):
    nodes = [ListNode(value) for value in values]
    for node, following in zip(nodes, nodes[1:]):
        node.next = following
    head = nodes[0] if nodes else None

    def valid(result):
        current = result
        for original_node in reversed(nodes):
            assert current is not None, "the reversed list is too short"
            assert current is original_node, "the result must reuse the original nodes, relinked in reverse"
            current = current.next
        assert current is None, "the last node's next must be None"
        return True

    check(lambda: Solution().reverseList(head), list(reversed(values)), inputs={"head": head}, valid=valid)


@pytest.mark.parametrize(
    "values",
    [
        param([1, 2, 3, 4, 5], id="example-1"),
        param([1, 2], id="example-2"),
        param([], id="example-3"),
        param([0], id="single"),
        param([-5_000, 0, 5_000, 0], id="value-bounds"),
        param([4, 4, 4, 4], id="duplicates"),
    ],
)
def test_examples_and_boundaries(values):
    """Examples and edge cases: the three LeetCode examples plus a single node, values at the limits,
    and equal values. The test checks that the result is the original nodes in reverse order."""
    assert_reversed(values)


@pytest.mark.parametrize(
    "values",
    [values for length in range(1, 5) for values in product((-1, 0, 1), repeat=length)],
)
def test_all_short_lists(values):
    """Brute-force check: every list of length 1-4 over the values -1, 0, 1, compared against the
    original nodes in reverse order."""
    assert_reversed(values)


def test_maximum_length():
    """Performance: a 5,000-node list alternating -5000 and 5000."""
    assert_reversed([-5_000 + 10_000 * (i % 2) for i in range(5_000)])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
