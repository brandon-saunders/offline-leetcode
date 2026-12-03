# Solution: Invert Binary Tree

## Baseline
- If the current node is `None`, return `None` as the base case.
- Swap the node's `left` and `right` child pointers in place.
- Recursively invert the new `left` and `right` subtrees.
- Return the original `root` node after all subtrees are inverted.

## Complexity
**Time**: O(n)
- Every node in the tree is visited exactly once.
- Swapping two child pointers at each node takes O(1) work.

```python
root.left, root.right = root.right, root.left  # O(1) swap per node
self.invertTree(root.left)                     # visits all n nodes once total
self.invertTree(root.right)
```

**Space**: O(h) (worst-case O(n))
- The recursion call stack grows up to the height `h` of the tree.
- Space is O(log n) for a balanced tree and O(n) for a completely skewed tree.

## Code
<details>
<summary>Solution: Iterative DFS (Stack)</summary>

```python
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if root is None:
            return None

        stack = [root]
        while stack:
            node = stack.pop()
            # Exchange left and right child links in place
            node.left, node.right = node.right, node.left
            if node.left is not None:
                stack.append(node.left)
            if node.right is not None:
                stack.append(node.right)

        return root

# Time:  O(n) — each node is pushed and popped once
# Space: O(h) — stack holds at most O(h) nodes (worst-case O(n))
```

</details>

<details>
<summary>Optimized: Recursive DFS</summary>

```python
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if root is None:
            return None

        # Swap children and recursively invert both subtrees
        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root

# Time:  O(n) — visits every node once with O(1) pointer swap
# Space: O(h) — recursion stack proportional to tree height h (worst-case O(n))
```

</details>
