# Solution: Subtree of Another Tree

## Baseline
- Traverse every node in `root` as a candidate root for `subRoot`.
- At each candidate node, run a lockstep DFS (`is_same_tree`) to verify that both trees have identical structure and node values.
- Return `True` as soon as any candidate matches `subRoot`, or `False` if none match.

## Complexity
**Time**: O(n · m)
- There are `n` candidate nodes in `root`, and checking exact tree equality against `subRoot` takes up to O(m) time per candidate.
- In the worst case (e.g., many repeated values), the equality check runs near-completely for each node, yielding O(n · m) total time.

```python
def dfs(node):                                # O(n) candidate roots
    if not node:
        return False
    if is_same(node, subRoot):                # Up to O(m) comparison per candidate
        return True
    return dfs(node.left) or dfs(node.right)
```

**Space**: O(h_root + h_sub)
- The outer traversal uses up to O(h_root) call stack space, and `is_same` uses up to O(h_sub) call stack space.
- In the worst case of skewed trees, this is O(n + m) auxiliary space.

## Code
<details>
<summary>Solution: DFS + Same-Tree Check</summary>

```python
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        def is_same(a: TreeNode | None, b: TreeNode | None) -> bool:
            if a is None and b is None:
                return True
            if a is None or b is None or a.val != b.val:
                return False
            return is_same(a.left, b.left) and is_same(a.right, b.right)

        if root is None:
            return False
        # Match at current node, or search left and right subtrees
        if is_same(root, subRoot):
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

# Time:  O(n · m)        — up to n candidate nodes in root, each compared against up to m nodes in subRoot
# Space: O(h_root + h_sub) — recursion stack for outer traversal and equality check (O(n + m) worst case)
```

</details>

## Bonus
### Preorder Serialization + KMP
- Serialize both `root` and `subRoot` in preorder with explicit `#` markers for null children so each tree maps uniquely to a token sequence.
- Because null markers prevent structural ambiguity, `subRoot` is a subtree of `root` if and only if its token list appears as a contiguous subarray of `root`'s token list.
- Build the KMP longest-prefix-suffix (LPS) table for `subRoot`'s tokens and scan `root`'s tokens in linear time to detect a match without backtracking.

**Time**: O(n + m) — linear preorder serialization of both trees plus linear KMP matching.
**Space**: O(n + m) — stores serialized token lists and the KMP LPS table.

<details>
<summary>Preorder Serialization + KMP</summary>

```python
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        def serialize(node: TreeNode | None) -> list[str]:
            # Include null markers so preorder uniquely determines tree structure
            tokens: list[str] = []
            stack = [node]
            while stack:
                curr = stack.pop()
                if curr is None:
                    tokens.append("#")
                else:
                    tokens.append(str(curr.val))
                    stack.append(curr.right)
                    stack.append(curr.left)
            return tokens

        text = serialize(root)
        pattern = serialize(subRoot)

        # Build KMP longest-prefix-suffix (LPS) table for pattern
        lps = [0] * len(pattern)
        length = 0
        for i in range(1, len(pattern)):
            while length > 0 and pattern[i] != pattern[length]:
                length = lps[length - 1]
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length

        # Run KMP search to check if pattern is a contiguous subarray of text
        j = 0
        for token in text:
            while j > 0 and token != pattern[j]:
                j = lps[j - 1]
            if token == pattern[j]:
                j += 1
                if j == len(pattern):
                    return True

        return False

# Time:  O(n + m) — linear preorder serialization of both trees plus linear KMP matching
# Space: O(n + m) — stores serialized token lists and the KMP LPS table
```

</details>
