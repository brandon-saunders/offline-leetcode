from collections import deque
import pytest

from problem import TreeNode, Solution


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
    ([6,2,8,0,4,7,9,None,None,3,5],2,8,6),
    ([6,2,8,0,4,7,9,None,None,3,5],2,4,2), ([2,1],2,1,2),
    ([6,2,8,0,4,7,9,None,None,3,5],5,3,4),
    ([0,-1000000000,1000000000],-1000000000,1000000000,0),
])
def test_examples_and_identity(values, p, q, expected):
    root = build(values)
    by_value = {n.val:n for n in nodes(root)}
    solution = Solution()
    assert solution.lowestCommonAncestor(root,by_value[p],by_value[q]) is by_value[expected]
    assert solution.lowestCommonAncestor(root,by_value[q],by_value[p]) is by_value[expected]


def test_deep_bst():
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
