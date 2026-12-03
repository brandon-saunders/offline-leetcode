# Solution: Construct Binary Tree from Preorder and Inorder Traversal

## Baseline
- Preorder traversal visits nodes in `root -> left -> right` order, so the next unconsumed preorder value is always the root of the current subtree.
- Build a hash map from each value in `inorder` to its index for O(1) root lookups.
- Maintain a preorder cursor and recursively build subtrees over an `[in_left, in_right]` range in `inorder`.
- Split the inorder range at `mid = index[root_val]`, building the left subtree on `[in_left, mid - 1]` before the right subtree on `[mid + 1, in_right]`.
- Stop and return `None` whenever `in_left > in_right`.

## Complexity
**Time**: O(n)
- Building the `inorder` value-to-index map takes O(n) time.
- Each of the `n` nodes is created once with O(1) index lookup and no array slicing, giving O(n) total time.

```python
inorder_idx = {val: i for i, val in enumerate(inorder)}  # O(n) preprocessing

def build(in_left: int, in_right: int) -> TreeNode | None:
    mid = inorder_idx[root_val]  # O(1) lookup per node
```

**Space**: O(n)
- The `inorder_idx` hash map stores `n` entries, taking O(n) auxiliary space.
- The recursion stack takes O(h) space (up to O(n) on a skewed tree), excluding the O(n) output tree.

```python
inorder_idx = {val: i for i, val in enumerate(inorder)}  # O(n) space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        if not preorder or not inorder:
            return None

        # First preorder element is the root; locate it in inorder with linear scan
        root_val = preorder[0]
        mid = inorder.index(root_val)

        root = TreeNode(root_val)
        # Slice arrays to partition left and right subtrees
        root.left = self.buildTree(preorder[1 : mid + 1], inorder[:mid])
        root.right = self.buildTree(preorder[mid + 1 :], inorder[mid + 1 :])
        return root

# Time:  O(n²) — O(n) index search and array slicing at each of n recursive calls on skewed trees
# Space: O(n²) — sliced copies of preorder/inorder across O(n) stack frames in the worst case
```

</details>

<details>
<summary>Optimized: Recursive DFS + Hash Map</summary>

```python
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        inorder_idx = {val: i for i, val in enumerate(inorder)}
        pre_idx = 0

        def build(in_left: int, in_right: int) -> TreeNode | None:
            nonlocal pre_idx
            if in_left > in_right:
                return None

            # Consume the next preorder value as the current subtree root
            root_val = preorder[pre_idx]
            pre_idx += 1
            root = TreeNode(root_val)

            # Build left subtree first to match preorder traversal order
            mid = inorder_idx[root_val]
            root.left = build(in_left, mid - 1)
            root.right = build(mid + 1, in_right)
            return root

        return build(0, len(inorder) - 1)

# Time:  O(n) — O(n) map build plus O(1) work per node
# Space: O(n) — hash map stores n indices plus O(h) recursion stack (excluding output tree)
```

</details>

## Bonus
### Iterative Stack
- Eliminate both recursion and the `inorder` hash map by walking `preorder` with an explicit stack of ancestors and a single `in_idx` pointer into `inorder`.
- While the stack top does not match `inorder[in_idx]`, the current node has not finished its left subtree, so attach the next preorder node as its left child and push it.
- Once the stack top matches `inorder[in_idx]`, pop all matching completed ancestors while advancing `in_idx`, then attach the next preorder node as the right child of the last popped node.

**Time**: O(n) — each node is created, pushed, and popped at most once.
**Space**: O(h) — explicit stack holds at most O(h) ancestors without a hash map (excluding output).

<details>
<summary>Iterative Stack</summary>

```python
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        if not preorder:
            return None

        root = TreeNode(preorder[0])
        stack = [root]
        in_idx = 0

        for j in range(1, len(preorder)):
            child = TreeNode(preorder[j])
            parent = stack[-1]
            # While the stack top hasn't matched inorder[in_idx], descend left
            if parent.val != inorder[in_idx]:
                parent.left = child
            else:
                # Pop completed ancestors; the last popped node owns this right child
                while stack and stack[-1].val == inorder[in_idx]:
                    parent = stack.pop()
                    in_idx += 1
                parent.right = child
            stack.append(child)

        return root

# Time:  O(n) — each node is created, pushed, and popped at most once
# Space: O(h) — explicit stack holds at most O(h) ancestors without a hash map (excluding output)
```

</details>
