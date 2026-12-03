from itertools import product

import pytest

from problem import ListNode, Solution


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
    [[1, 2, 3, 4, 5], [1, 2], [], [0], [-5_000, 0, 5_000, 0], [4, 4, 4, 4]],
    ids=["example-1", "example-2", "example-3", "single", "value-bounds", "duplicates"],
)
def test_examples_and_boundaries(values):
    assert_reversed(values)


@pytest.mark.parametrize(
    "values",
    [values for length in range(1, 5) for values in product((-1, 0, 1), repeat=length)],
)
def test_all_short_lists(values):
    assert_reversed(values)


def test_maximum_length():
    assert_reversed([-5_000 + 10_000 * (i % 2) for i in range(5_000)])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
