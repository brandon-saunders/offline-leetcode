from itertools import combinations_with_replacement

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


def check_merge(left, right):
    first, first_nodes = make_list(left)
    second, second_nodes = make_list(right)
    originals = first_nodes + second_nodes
    saved = {id(node): node.val for node in originals}
    expected = sorted(left + right)

    def valid(result):
        actual = read_nodes(result, len(originals))
        assert [node.val for node in actual] == expected, "the values are not the sorted merge of both lists"
        assert len({id(node) for node in actual}) == len(originals), "a node appears more than once"
        assert {id(node) for node in actual} == set(saved), \
            "the result must be made of the original nodes (spliced, not new ListNode objects)"
        assert all(node.val == saved[id(node)] for node in actual), "a node's value was changed"
        return True

    check(lambda: Solution().mergeTwoLists(first, second), expected,
          inputs={"list1": first, "list2": second}, valid=valid)


@pytest.mark.parametrize("left,right", [
    param([1,2,4], [1,3,4], id="example-1"),
    param([], [], id="example-2"),
    param([], [0], id="example-3"),
    param([0], [], id="second-empty"),
    param([-100,-100,100], [-100,0,100], id="min-max-values-with-ties"),
    param([1,1,1], [1,1], id="all-equal"),
    param(list(range(-100, -50)), list(range(50)), id="all-left-before-right"),
])
def test_examples_and_boundaries(left, right):
    """Examples and edge cases: the three LeetCode examples plus an empty second list, ties at the
    value limits, all-equal values, and two 50-node lists that do not interleave. The test checks
    that the result uses the original nodes."""
    check_merge(left, right)


def test_all_small_sorted_pairs():
    """Brute-force check: every pair of sorted lists of length 0-3 over the values -1, 0, 1, compared
    against sorted(left + right)."""
    lists = [list(v) for length in range(4)
             for v in combinations_with_replacement((-1, 0, 1), length)]
    for left in lists:
        for right in lists:
            check_merge(left, right)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
