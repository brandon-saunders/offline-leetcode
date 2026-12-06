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


def check_sum(left, right, expected):
    l1, _ = make_list(left)
    l2, _ = make_list(right)

    def valid(result):
        actual = read_nodes(result, len(expected))
        assert [node.val for node in actual] == expected, "the digits do not match the expected sum"
        return True

    check(lambda: Solution().addTwoNumbers(l1, l2), expected, inputs={"l1": l1, "l2": l2}, valid=valid)


@pytest.mark.parametrize("left,right,expected", [
    param([2,4,3], [5,6,4], [7,0,8], id="example-1"),
    param([0], [0], [0], id="example-2"),
    param([9,9,9,9,9,9,9], [9,9,9,9], [8,9,9,9,0,0,0,1], id="example-3"),
    param([9], [1], [0,1], id="final-carry"),
    param([0], [7,0,1], [7,0,1], id="zero-plus-longer"),
    param([1], [9,9,9], [0,0,0,1], id="carry-through-longer-list"),
    param([9] * 100, [1], [0] * 100 + [1], id="max-length-carry-chain"),
    param([9] * 100, [9] * 100, [8] + [9] * 99 + [1], id="max-length-both"),
])
def test_examples_and_boundaries(left, right, expected):
    """Examples and edge cases: the three LeetCode examples plus a final carry, lists of different
    lengths, and 100-digit carry chains."""
    check_sum(left, right, expected)


def test_small_integer_oracle():
    """Brute-force check: every a in 0..120 step 7 and b in 0..150 step 11, compared against the
    digits of a + b in reverse order."""
    for a in range(0, 121, 7):
        for b in range(0, 151, 11):
            left = [int(d) for d in reversed(str(a))]
            right = [int(d) for d in reversed(str(b))]
            expected = [int(d) for d in reversed(str(a + b))]
            check_sum(left, right, expected)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
