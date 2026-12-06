from collections import deque
import random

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


@pytest.mark.parametrize("values,target,expected", [
    param([3,4,5,1,2],[4,1,2],True, id="example-1"),
    param([3,4,5,1,2,None,None,None,None,0],[4,1,2],False, id="example-2"),
    param([1],[1],True, id="single-node-match", marks=hint("The whole tree counts as its own subtree.")),
    param([1,1],[1,1],True, id="whole-tree-match", marks=hint("root itself equals subRoot, so check the root before its children.")),
    param([1,2],[1,None,2],False, id="same-values-other-side",
          marks=hint("2 is a left child in root but a right child in subRoot. Structure must match, not only values.")),
    param([12],[2],False, id="digit-inside-number",
          marks=hint("A string encoding without a separator before each value finds '2' inside '12'.")),
    param([1,1,None,1,2],[1,1,2],True, id="match-after-false-start",
          marks=hint("The root matches subRoot's value but not its shape. The real match is root.left, so keep searching after a failed compare.")),
    param([-10000,10000],[-10000,10000],True, id="extreme-values",
          marks=hint("Values at -10^4 and 10^4 must survive any encoding, minus sign included.")),
    param([1,2],[1],False, id="extra-descendant",
          marks=hint("Leaf 1 in subRoot meets node 1 in root, which still has child 2. All descendants must match, so this is False.")),
])
def test_examples_and_structural_mismatches(values, target, expected):
    """Examples and edge cases: the two LeetCode examples plus whole-tree matches, mirrored children,
    a value that appears inside a longer number, and partial matches that have extra descendants.
    The result must be the bool True or False (checked with `is`).

    - The same-tree check must return False when exactly one side is None. A missing child on one side and a real child on the other is a mismatch.
    - If isSubtree only compares at the root and its direct children, deeper matches are missed. Recurse into both subtrees of root.
    - With string serialization, add a marker for None children and a separator before each value, for example ",12" and ",#".
    - Return a real bool. Returning None, 0, or a node fails the `is True` / `is False` check.
    """
    root,sub = build(values),build(target)
    assert Solution().isSubtree(root,sub) is expected


def test_against_nested_tuple_oracle():
    """Brute-force check: 150 random pairs (seed 572) of a 1-40 node root and a 1-10 node subRoot, values
    in [0, 2], compared against freezing every subtree of root into nested tuples and checking equality.

    - Values repeat often, so many nodes match subRoot's root value but differ lower down. The compare must walk the whole subRoot.
    - Leaves in subRoot must line up with leaves in root. A node that has children where subRoot has None is a mismatch.
    - Do not short-circuit on the first value match. If the compare fails there, keep searching the rest of root.
    """
    rng = random.Random(572)
    def frozen(node):
        return None if node is None else (node.val,frozen(node.left),frozen(node.right))
    for _ in range(150):
        root = random_tree(rng,rng.randint(1,40),lambda _: rng.randint(0,2))
        sub = random_tree(rng,rng.randint(1,10),lambda _: rng.randint(0,2))
        expected = any(frozen(n) == frozen(sub) for n in nodes(root))
        assert Solution().isSubtree(root,sub) is expected


def test_deep_repeated_values():
    """Performance: root is a left-only chain of 2,000 zeros and subRoot a chain of 1,000 zeros (True), then
    subRoot's bottom value changes to 1 (False).

    - Only the bottom 1,000 nodes of root match, because subRoot's last node must be a leaf in root too. A match at the top fails at depth 1,000.
    - The DFS + same-tree check is O(n * m), about 2 million steps here. Serialization plus KMP or a hash of each subtree is O(n + m).
    - After the change, the only difference is the deepest node. Compare every value, not just the root and shape.
    - Recursion goes up to 2,000 + 1,000 deep. That works with the raised limit, but an iterative compare avoids it.
    """
    root = TreeNode(0)
    node = root
    for _ in range(1999):
        node.left = TreeNode(0)
        node = node.left
    target = TreeNode(0)
    node = target
    for _ in range(999):
        node.left = TreeNode(0)
        node = node.left
    assert Solution().isSubtree(root,target) is True
    node.val = 1
    assert Solution().isSubtree(root,target) is False


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
