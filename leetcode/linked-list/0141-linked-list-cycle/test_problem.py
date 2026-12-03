import pytest

from problem import ListNode, Solution


def check_case(values, pos):
    nodes = [ListNode(value) for value in values]
    for node, following in zip(nodes, nodes[1:]):
        node.next = following
    if nodes and pos >= 0:
        nodes[-1].next = nodes[pos]
    head = nodes[0] if nodes else None
    assert Solution().hasCycle(head) is (pos >= 0)


@pytest.mark.parametrize('values, pos', [
    ([3, 2, 0, -4], 1), ([1, 2], 0), ([1], -1),
    ([], -1), ([1], 0), ([1, 1], -1),
    ([-100000, 100000], -1), ([0, 0, 0, 0], 3),
])
def test_examples_and_boundaries(values, pos):
    check_case(values, pos)


def test_all_small_shapes():
    for length in range(1, 35):
        for pos in range(-1, length):
            check_case([5] * length, pos)


@pytest.mark.parametrize('pos', [-1, 0, 1, 5000, 9999])
def test_maximum_length(pos):
    check_case([i % 3 for i in range(10000)], pos)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
