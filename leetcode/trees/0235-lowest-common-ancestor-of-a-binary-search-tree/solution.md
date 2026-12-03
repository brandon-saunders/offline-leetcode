# Solution: Lowest Common Ancestor of a Binary Search Tree

## Baseline
- Exploit the BST ordering property to walk downward from `root` without searching both subtrees.
- If both `p.val` and `q.val` are smaller than `current.val`, move to `current.left`.
- If both `p.val` and `q.val` are larger than `current.val`, move to `current.right`.
- Otherwise, `current` is the split point (or equals `p` or `q`), so return `current` as the lowest common ancestor.

## Complexity
**Time**: O(h)
- Each loop iteration moves one level deeper down a single root-to-node path.
- In a balanced BST this takes O(log n) time, and in a skewed BST it takes O(n) time.

```python
while current is not None:          # at most h iterations along one path
    if current.val < low:
        current = current.right
    elif current.val > high:
        current = current.left
    else:
        return current
```

**Space**: O(1)
- The iterative descent only tracks a single pointer `current` and two boundary integers.

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # General binary tree LCA that ignores BST ordering
        if root is None or root is p or root is q:
            return root

        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        if left is not None and right is not None:
            return root
        return left if left is not None else right

# Time:  O(n) — may visit every node in the tree
# Space: O(h) — recursion stack proportional to tree height h
```

</details>

<details>
<summary>Optimized: Recursive BST Search</summary>

```python
class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # Both targets lie strictly in the left subtree
        if p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left, p, q)
        # Both targets lie strictly in the right subtree
        if p.val > root.val and q.val > root.val:
            return self.lowestCommonAncestor(root.right, p, q)
        # Split point reached (or root is p or q)
        return root

# Time:  O(h) — follows a single root-to-split-point path
# Space: O(h) — recursion stack up to tree height h
```

</details>

<details>
<summary>Optimized: Iterative BST Search</summary>

```python
class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        low, high = (p.val, q.val) if p.val < q.val else (q.val, p.val)
        current = root

        while current is not None:
            if current.val < low:
                # Both targets are in the right subtree
                current = current.right
            elif current.val > high:
                # Both targets are in the left subtree
                current = current.left
            else:
                # First node between low and high inclusive is the LCA
                return current

        raise ValueError("Targets are not both in the tree")

# Time:  O(h) — descends at most h levels down one path (O(log n) balanced, O(n) skewed)
# Space: O(1) — uses only constant pointer variables
```

</details>
