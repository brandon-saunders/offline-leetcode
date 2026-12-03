import pytest

from problem import ListNode, Solution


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
    assert Solution().reorderList(head) is None
    current = head
    for node in expected:
        assert current is node
        current = current.next
    assert current is None
    assert [node.val for node in nodes] == values


@pytest.mark.parametrize('values', [
    [1, 2, 3, 4], [1, 2, 3, 4, 5], [1], [1, 2], [1, 2, 3],
    [1000, 1, 1000, 1, 1000, 1], [7] * 7,
])
def test_examples_and_boundaries(values):
    check_reorder(values)


def test_short_lengths():
    for length in range(1, 101):
        check_reorder([1 + i % 1000 for i in range(length)])


def test_maximum_length():
    check_reorder([1 + i % 1000 for i in range(50000)])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
