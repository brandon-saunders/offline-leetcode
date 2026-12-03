from itertools import product

import pytest

from problem import Node, Solution


def check_copy(pairs):
    originals = [Node(value) for value, _ in pairs]
    for i, node in enumerate(originals):
        node.next = originals[i + 1] if i + 1 < len(originals) else None
        target = pairs[i][1]
        node.random = originals[target] if target is not None else None
    saved = [(node.val, node.next, node.random) for node in originals]
    result = Solution().copyRandomList(originals[0] if originals else None)
    copies = []
    for value, _ in pairs:
        assert isinstance(result, Node)
        assert result.val == value
        assert result not in originals
        assert result not in copies
        copies.append(result)
        result = result.next
    assert result is None
    for copied, (_, target) in zip(copies, pairs, strict=True):
        assert copied.random is (copies[target] if target is not None else None)
    for node, (value, following, random) in zip(originals, saved, strict=True):
        assert node.val == value
        assert node.next is following
        assert node.random is random


@pytest.mark.parametrize('pairs', [
    [(7, None), (13, 0), (11, 4), (10, 2), (1, 0)],
    [(1, 1), (2, 1)],
    [(3, None), (3, 0), (3, None)],
    [], [(0, None)], [(0, 0)], [(-10000, 1), (10000, 0)],
])
def test_examples_and_boundaries(pairs):
    check_copy(pairs)


def test_all_short_random_graphs():
    for length in range(1, 5):
        for targets in product([None, *range(length)], repeat=length):
            check_copy([(7, target) for target in targets])


def test_maximum_length():
    check_copy([(i - 500, (i + 499) % 1000) for i in range(1000)])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
