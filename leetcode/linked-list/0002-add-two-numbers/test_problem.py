import pytest
from pytest import param

from problem import ListNode, Solution

hint = pytest.mark.hint


def make_list(values):
    nodes = [ListNode(value) for value in values]
    for node, following in zip(nodes, nodes[1:]):
        node.next = following
    return (nodes[0] if nodes else None), nodes


def read_nodes(head, expected_length):
    nodes = []
    for _ in range(expected_length):
        assert head is not None, "Result ended before the expected length"
        nodes.append(head)
        head = head.next
    assert head is None, "Result has extra nodes or a cycle"
    return nodes


def assert_node_order(head, expected, original_values):
    actual = read_nodes(head, len(expected))
    assert all(a is e for a, e in zip(actual, expected))
    assert [node.val for node in actual] == original_values


def check_sum(left, right, expected):
    l1, _ = make_list(left)
    l2, _ = make_list(right)
    result = Solution().addTwoNumbers(l1, l2)
    actual = read_nodes(result, len(expected))
    assert [node.val for node in actual] == expected, repr((left, right))


@pytest.mark.parametrize("left,right,expected", [
    param([2,4,3], [5,6,4], [7,0,8], id="example-1"),
    param([0], [0], [0], id="example-2"),
    param([9,9,9,9,9,9,9], [9,9,9,9], [8,9,9,9,0,0,0,1], id="example-3"),
    param([9], [1], [0,1], id="final-carry", marks=hint("9 + 1 = 10: the leftover carry needs one extra node at the end.")),
    param([0], [7,0,1], [7,0,1], id="zero-plus-longer", marks=hint("Adding 0 to a longer list copies the rest of the longer list's digits.")),
    param([1], [9,9,9], [0,0,0,1], id="carry-through-longer-list", marks=hint("The carry runs through every 9 of the longer list after the short list ends, then adds a new node.")),
    param([9] * 100, [1], [0] * 100 + [1], id="max-length-carry-chain", marks=hint("A carry through 100 nines gives 100 zeros and a final 1, so the carry must survive every step.")),
    param([9] * 100, [9] * 100, [8] + [9] * 99 + [1], id="max-length-both", marks=hint("Two 100-digit lists of 9s: each digit sum is 18 or 19, and the final carry adds a 101st node.")),
])
def test_examples_and_boundaries(left, right, expected):
    """Examples and edge cases: the three LeetCode examples plus a final carry, lists of different
    lengths, and 100-digit carry chains.

    - Keep looping while either list has nodes or carry is nonzero. Stopping when both lists end drops the last carry.
    - Treat a missing node as digit 0 once the shorter list runs out, and keep moving along the longer one.
    - Each new digit is (a + b + carry) % 10 and the new carry is (a + b + carry) // 10.
    """
    check_sum(left, right, expected)


def test_small_integer_oracle():
    """Brute-force check: every a in 0..120 step 7 and b in 0..150 step 11, compared against the
    digits of a + b in reverse order. The Message line shows the (left, right) digit lists.

    - Sums like 119 + 22 = 141 carry into a new place. A carry left over after both lists end needs its own node.
    - Zero is the single node [0]. 0 + 0 must return [0], not None, and zero digits in the middle (100 + 0) must stay.
    - Digits are stored least significant first. Do not reverse the lists before adding.
    """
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
