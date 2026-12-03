from collections import deque

import pytest

from problem import TreeNode, Solution


def tree(values):
    if not values:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        for side in ("left", "right"):
            if i < len(values) and values[i] is not None:
                child = TreeNode(values[i])
                setattr(node, side, child)
                queue.append(child)
            i += 1
    return root


def chain(values, side="right"):
    root = None
    for value in reversed(values):
        node = TreeNode(value)
        setattr(node, side, root)
        root = node
    return root


@pytest.mark.parametrize("p, q, expected", [
    ([1, 2, 3], [1, 2, 3], True),
    ([1, 2], [1, None, 2], False),
    ([1, 2, 1], [1, 1, 2], False),
    ([], [], True),
    ([], [0], False),
    ([0], [], False),
    ([1, 1, None, 1], [1, None, 1, None, 1], False),
    ([-10_000, None, 10_000], [-10_000, None, 10_000], True),
    ([1, 2, 3, None, 4], [1, 2, 3, 4], False),
])
def test_examples_and_structure(p, q, expected):
    assert Solution().isSameTree(tree(p), tree(q)) is expected


def test_maximum_size_and_deep_mismatch():
    first = chain([7] * 100)
    second = chain([7] * 100)
    solver = Solution()
    assert solver.isSameTree(first, second) is True
    assert solver.isSameTree(first, first) is True
    last = second
    while last.right is not None:
        last = last.right
    last.val = 8
    assert solver.isSameTree(first, second) is False


def test_small_trees_pairwise():
    shapes = [[], [0], [1], [1, 0], [1, None, 0], [1, 0, 0],
              [1, 0, 1], [1, 1, 0], [1, 0, None, None, 1]]
    for a in shapes:
        for b in shapes:
            assert Solution().isSameTree(tree(a), tree(b)) is (a == b)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
