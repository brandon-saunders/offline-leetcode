import pytest
from pytest import param

from problem import ListNode, Solution
from testinfo import check


def check_reorder(values):
    nodes = [ListNode(value) for value in values]
    for node, following in zip(nodes, nodes[1:]):
        node.next = following
    expected = []
    left, right = 0, len(nodes) - 1
    while left <= right:
        expected.append(nodes[left])
        if left != right:
            expected.append(nodes[right])
        left += 1
        right -= 1
    head = nodes[0]
    returned = []

    def run():
        returned.append(Solution().reorderList(head))
        return head

    def valid(result):
        assert returned[0] is None, "reorderList must return None and modify the list in place"
        current = result
        for index, node in enumerate(expected):
            assert current is node, f"position {index} does not hold the expected original node"
            current = current.next
        assert current is None, "the reordered list has extra nodes or a cycle"
        assert [node.val for node in nodes] == values, "a node's value was changed"
        return True

    check(run, [node.val for node in expected], inputs={"head": head}, valid=valid)


@pytest.mark.parametrize('values', [
    param([1, 2, 3, 4], id="example-1"),
    param([1, 2, 3, 4, 5], id="example-2"),
    param([1], id="single-node"),
    param([1, 2], id="two-nodes"),
    param([1, 2, 3], id="three-nodes"),
    param([1000, 1, 1000, 1, 1000, 1], id="repeated-values"),
    param([7] * 7, id="all-equal"),
])
def test_examples_and_boundaries(values):
    """Examples and edge cases: the two LeetCode examples plus one, two, and three nodes and lists of
    repeated values. The method must return None and relink the original nodes in place."""
    check_reorder(values)


def test_short_lengths():
    """Brute-force check: every length 1-100, compared against taking nodes alternately from the
    front and the back."""
    for length in range(1, 101):
        check_reorder([1 + i % 1000 for i in range(length)])


def test_maximum_length():
    """Performance: a 50,000-node list."""
    check_reorder([1 + i % 1000 for i in range(50000)])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
