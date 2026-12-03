# Solution: Validate Binary Search Tree

## Baseline
- Perform an iterative inorder traversal using an explicit stack, which visits a valid BST's nodes in strictly increasing order.
- Track the value of the most recently visited node in `previous`, initialized to `None` to avoid finite sentinel edge cases.
- At each visited node, return `False` immediately if `previous is not None` and `current.val <= previous`.
- Otherwise update `previous = current.val` and continue into the right subtree.
- Return `True` if the entire traversal completes without violating strict ordering.

## Complexity
**Time**: O(n)
- Every node in the tree is pushed onto and popped from the stack at most once.
- Each node performs O(1) comparison work, yielding O(n) total time.

```python
while path or current is not None:       # Visits each of the n nodes once -> O(n)
    while current is not None:
        path.append(current)
        current = current.left
    current = path.pop()
    if previous is not None and current.val <= previous:
        return False
```

**Space**: O(h)
- The explicit stack stores nodes along the current root-to-leaf path, reaching at most the tree height `h` (O(log n) balanced, O(n) skewed).

```python
path = []  # Holds at most h ancestor nodes -> O(h) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def all_in_range(node: TreeNode | None, low: float, high: float) -> bool:
            if node is None:
                return True
            if not (low < node.val < high):
                return False
            return all_in_range(node.left, low, high) and all_in_range(node.right, low, high)

        if root is None:
            return True
        # Re-scan entire left and right subtrees at every node
        if not all_in_range(root.left, float("-inf"), root.val):
            return False
        if not all_in_range(root.right, root.val, float("inf")):
            return False
        return self.isValidBST(root.left) and self.isValidBST(root.right)

# Time:  O(n²) worst case (O(n log n) balanced) — scans entire subtrees from each node
# Space: O(h) — recursion stack proportional to tree height h
```

</details>

<details>
<summary>Optimized: DFS with Value Bounds</summary>

```python
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def dfs(node: TreeNode | None, low: float, high: float) -> bool:
            if node is None:
                return True
            # Every node must stay strictly within its ancestor-imposed bounds
            if not (low < node.val < high):
                return False
            return dfs(node.left, low, node.val) and dfs(node.right, node.val, high)

        return dfs(root, float("-inf"), float("inf"))

# Time:  O(n) — visits each node once with O(1) work
# Space: O(h) — recursion stack up to tree height h (O(n) worst case)
```

</details>

<details>
<summary>Optimized: Iterative Inorder Traversal</summary>

```python
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        path = []
        current = root
        previous = None

        # Inorder traversal must produce a strictly increasing sequence
        while path or current is not None:
            while current is not None:
                path.append(current)
                current = current.left
            current = path.pop()
            if previous is not None and current.val <= previous:
                return False
            previous = current.val
            current = current.right

        return True

# Time:  O(n) — each node is pushed and popped once
# Space: O(h) — explicit stack holds up to tree height h nodes
```

</details>
