# Solution: Same Tree

## Baseline
- Traverse both trees simultaneously in lockstep, comparing corresponding node pairs `(a, b)` starting from `(p, q)`.
- If both nodes are `None`, that branch matches and needs no further exploration.
- If only one node is `None` or their values differ (`a.val != b.val`), immediately return `False`.
- Otherwise, recursively (or via a stack) verify both the left child pair `(a.left, b.left)` and the right child pair `(a.right, b.right)`.
- Return `True` once every corresponding position in both trees has been verified.

## Complexity
**Time**: O(min(n, m))
- Each corresponding pair of nodes is visited at most once, and traversal stops early on the first structural or value mismatch.
- In the worst case (identical trees), all `n` nodes are visited.

```python
def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
    if p is None or q is None:
        return p is q
    if p.val != q.val:
        return False
    return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)  # O(min(n, m)) visits
```

**Space**: O(min(h_p, h_q))
- The recursion stack (or explicit DFS stack) grows up to the smaller tree height (O(log n) balanced, O(n) skewed).

## Code
<details>
<summary>Solution: Recursive DFS</summary>

```python
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        # Both empty -> match; only one empty -> structural mismatch
        if p is None or q is None:
            return p is q
        if p.val != q.val:
            return False
        # Both subtrees must match in structure and values
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)

# Time:  O(min(n, m))     — visits each corresponding node pair at most once
# Space: O(min(h_p, h_q)) — recursion stack bounded by the smaller tree height
```

</details>

<details>
<summary>Solution: Iterative DFS</summary>

```python
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        pairs = [(p, q)]

        while pairs:
            a, b = pairs.pop()
            if a is None or b is None:
                if a is not b:
                    return False
                continue
            if a.val != b.val:
                return False
            # Push corresponding child pairs to compare in lockstep
            pairs.append((a.right, b.right))
            pairs.append((a.left, b.left))

        return True

# Time:  O(min(n, m))     — visits each corresponding node pair at most once
# Space: O(min(h_p, h_q)) — explicit stack bounded by the smaller tree height
```

</details>
