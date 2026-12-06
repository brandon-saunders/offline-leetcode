from itertools import product

import pytest
from pytest import param

from problem import ListNode, Solution
from testinfo import check


def make_list(values):
    nodes = [ListNode(value) for value in values]
    for node, following in zip(nodes, nodes[1:]):
        node.next = following
    return (nodes[0] if nodes else None), nodes


def read_nodes(head, expected_length):
    nodes = []
    for _ in range(expected_length):
        assert head is not None, "the result list is shorter than expected"
        nodes.append(head)
        head = head.next
    assert head is None, "the result list has extra nodes or a cycle"
    return nodes


def check_merge(values):
    heads = [make_list(group)[0] for group in values]
    expected = sorted(value for group in values for value in group)

    def valid(result):
        actual = read_nodes(result, len(expected))
        assert [node.val for node in actual] == expected, "the values are not the sorted merge of all lists"
        return True

    check(lambda: Solution().mergeKLists(heads), expected, inputs={"lists": heads}, valid=valid)


@pytest.mark.parametrize("values", [
    param([[1,4,5],[1,3,4],[2,6]], id="example-1"),
    param([], id="example-2"),
    param([[]], id="example-3"),
    param([[],[],[]], id="all-empty"),
    param([[1,1], [1], [1,1,1]], id="all-equal"),
    param([[], [-10000,0,10000], []], id="one-nonempty-between-empties"),
    param([[-3,-2,-1]], id="single-list"),
    param([[1,100], [2,3], [4,5], [0,101]], id="interleaved-ranges"),
])
def test_examples_and_ties(values):
    """Examples and edge cases: the three LeetCode examples plus all-empty lists, equal values in
    every list, one non-empty list, a single list, and lists whose ranges interleave."""
    check_merge(values)


def test_small_list_combinations():
    """Brute-force check: every choice of 3 lists from [], [-1], [0,0], [-1,1], [1,1] (125 cases),
    compared against sorting all values together."""
    choices = [[], [-1], [0,0], [-1,1], [1,1]]
    for groups in product(choices, repeat=3):
        check_merge(groups)


def test_maximum_list_count():
    """Performance: 10,000 single-node lists with values in -50..50 and many repeats."""
    check_merge([[(i * 37) % 101 - 50] for i in range(10000)])


def test_maximum_total_nodes_in_long_lists():
    """Performance: 20 lists of 500 consecutive values each, 10,000 nodes in total, covering -10000..9999."""
    check_merge([list(range(start, start + 500))
                          for start in range(-10000, 10000, 1000)])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
