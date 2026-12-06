from collections import deque
import pytest
from pytest import param

from problem import TreeNode, Solution
from testinfo import check


def build(values):
    if not values:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    index = 1
    while queue and index < len(values):
        node = queue.popleft()
        for side in ("left", "right"):
            if index < len(values):
                value = values[index]
                index += 1
                if value is not None:
                    child = TreeNode(value)
                    setattr(node, side, child)
                    queue.append(child)
    return root


def nodes(root):
    result = []
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        result.append(node)
        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)
    return result


def shape(root):
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(None if node is None else node.val)
        if node is not None:
            queue.extend((node.left, node.right))
    while result and result[-1] is None:
        result.pop()
    return result


def random_tree(rng, count, values):
    if count == 0:
        return None
    made = [TreeNode(values(i)) for i in range(count)]
    slots = [(made[0], "left"), (made[0], "right")]
    for child in made[1:]:
        index = rng.randrange(len(slots))
        parent, side = slots.pop(index)
        setattr(parent, side, child)
        slots.extend(((child, "left"), (child, "right")))
    return made[0]


@pytest.mark.parametrize("values,p,q,expected", [
    param([6,2,8,0,4,7,9,None,None,3,5],2,8,6, id="example-1"),
    param([6,2,8,0,4,7,9,None,None,3,5],2,4,2, id="example-2"),
    param([2,1],2,1,2, id="example-3"),
    param([6,2,8,0,4,7,9,None,None,3,5],5,3,4, id="split-below-root"),
    param([0,-1000000000,1000000000],-1000000000,1000000000,0, id="extreme-values"),
])
def test_examples_and_identity(values, p, q, expected):
    """Examples and edge cases: the three LeetCode examples, a split two levels below the root, and
    the extreme values. Each case runs with (p, q) and again with (q, p), and the result must be the
    tree's own node object (checked with `is`)."""
    root = build(values)
    by_value = {n.val:n for n in nodes(root)}
    solution = Solution()
    check_lca(solution, root, by_value[p], by_value[q], by_value[expected])
    check_lca(solution, root, by_value[q], by_value[p], by_value[expected])


def check_lca(solver, root, p, q, expected):
    def valid(result):
        assert result is expected, f"the result must be the input tree's node with value {expected.val}"
        return True

    check(lambda: solver.lowestCommonAncestor(root, p, q), expected,
          inputs={"root": root, "p": p.val, "q": q.val}, valid=valid,
          note=f"the input tree's node with value {expected.val}, shown as its subtree")


def test_deep_bst():
    """Performance: a right-only chain of 100,000 nodes (0 to 99,999) with p = 99,999 (the last node) and
    q = 99,998 (its parent); the answer is the node 99,998."""
    root = TreeNode(0)
    node = root
    p = None
    for value in range(1,100000):
        node.right = TreeNode(value)
        node = node.right
        if value == 99998:
            p = node
    check_lca(Solution(), root, node, p, p)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
