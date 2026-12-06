from collections import deque
import pytest
from pytest import param

from problem import TreeNode, Solution

hint = pytest.mark.hint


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
    param([6,2,8,0,4,7,9,None,None,3,5],5,3,4, id="split-below-root",
          marks=hint("3 and 5 both sit under 2 and then under 4, so the walk must go two levels down before splitting at 4.")),
    param([0,-1000000000,1000000000],-1000000000,1000000000,0, id="extreme-values",
          marks=hint("Values at -10^9 and 10^9 split at the root 0. Sentinels such as -1 or 10^9 for 'not set' collide with real values.")),
])
def test_examples_and_identity(values, p, q, expected):
    """Examples and edge cases: the three LeetCode examples, a split two levels below the root, and
    the extreme values. Each case runs with (p, q) and again with (q, p), and the result must be the
    tree's own node object (checked with `is`).

    - Return the node, not node.val, and not a new TreeNode with the same value.
    - When one target is an ancestor of the other (example 2 and 3), the ancestor itself is the answer. Use <= / >= or an "otherwise return current" branch, not strict comparisons on both sides.
    - The answer must not depend on argument order. Compare against min(p.val, q.val) and max(p.val, q.val), or test both values in each branch.
    - Compare values (p.val < node.val), not node objects, when deciding which way to go.
    """
    root = build(values)
    by_value = {n.val:n for n in nodes(root)}
    solution = Solution()
    assert solution.lowestCommonAncestor(root,by_value[p],by_value[q]) is by_value[expected]
    assert solution.lowestCommonAncestor(root,by_value[q],by_value[p]) is by_value[expected]


def test_deep_bst():
    """Performance: a right-only chain of 100,000 nodes (0 to 99,999) with p = 99,999 (the last node) and
    q = 99,998 (its parent); the answer is the node 99,998.

    - Use the BST order to walk one path from the root in O(h). Anything that rescans subtrees per node (for example a contains() check at each step) is O(n^2) on this chain.
    - The path is 100,000 deep. An iterative loop needs no recursion at all; recursive code depends on the raised recursion limit.
    - q is p's parent, so the stop condition must fire at a node equal to one of the targets.
    """
    root = TreeNode(0)
    node = root
    p = None
    for value in range(1,100000):
        node.right = TreeNode(value)
        node = node.right
        if value == 99998:
            p = node
    assert Solution().lowestCommonAncestor(root,node,p) is p


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
