# Solution: Kth Smallest Element in a BST

## Baseline
- An inorder traversal of a BST visits all node values in ascending sorted order.
- Use an explicit stack to simulate inorder traversal iteratively without building a full sorted array.
- Repeatedly push the current node and descend left until reaching `None`, then pop the top node as the next smallest value.
- Decrement `k` on each pop and immediately return the node's value when `k` reaches `0`.
- Otherwise move to the popped node's right child and continue.

## Complexity
**Time**: O(h + k)
- Descending the initial left spine takes at most O(h) steps to reach the smallest node.
- After that, the traversal pops `k` nodes before terminating, giving O(h + k) total time (worst-case O(n)).

```python
while current is not None or stack:
    while current is not None:      # at most h steps down initially
        stack.append(current)
        current = current.left
    current = stack.pop()           # executes exactly k times
    k -= 1
    if k == 0:
        return current.val
```

**Space**: O(h)
- The explicit stack stores only ancestors along the current root-to-node path, using at most O(h) space.
- Space is O(log n) for a balanced BST and O(n) for a skewed BST.

```python
stack: list[TreeNode] = []          # holds at most h ancestor nodes
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        values: list[int] = []

        def inorder(node: TreeNode | None) -> None:
            if node is None:
                return
            inorder(node.left)
            values.append(node.val)
            inorder(node.right)

        inorder(root)
        return values[k - 1]

# Time:  O(n) — traverses the entire BST regardless of k
# Space: O(n) — stores all n values in a list plus O(h) recursion stack
```

</details>

<details>
<summary>Optimized: Iterative Inorder Traversal</summary>

```python
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        stack: list[TreeNode] = []
        current = root

        while current is not None or stack:
            # Descend to the leftmost unvisited node
            while current is not None:
                stack.append(current)
                current = current.left

            # Pop the next smallest node in BST order
            current = stack.pop()
            k -= 1
            if k == 0:
                return current.val

            # Continue inorder traversal in the right subtree
            current = current.right

        raise ValueError("k is out of range")

# Time:  O(h + k) — descends height h then pops k nodes before stopping early
# Space: O(h)     — stack stores at most the tree height h (worst-case O(n))
```

</details>

## Bonus
### Morris Inorder Traversal
- Perform an inorder traversal in O(1) auxiliary space by temporarily threading each node's inorder predecessor's null `right` pointer back to the current node.
- Whenever a node has no left child or is revisited via an existing thread, remove any temporary thread, decrement `k`, and record the node's value when `k` reaches `0`.
- Continue to the end of the traversal rather than returning early so every temporary thread is removed and the original BST structure is restored.

**Time**: O(n) — each edge is traversed at most twice to create and remove threads.
**Space**: O(1) — uses temporary right pointers instead of a stack or recursion.

<details>
<summary>Morris Inorder Traversal</summary>

```python
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        current = root
        answer = -1

        while current is not None:
            if current.left is None:
                k -= 1
                if k == 0:
                    answer = current.val
                current = current.right
            else:
                # Find the inorder predecessor in the left subtree
                predecessor = current.left
                while predecessor.right is not None and predecessor.right is not current:
                    predecessor = predecessor.right

                if predecessor.right is None:
                    # Create a temporary thread back to current
                    predecessor.right = current
                    current = current.left
                else:
                    # Remove the temporary thread and visit current
                    predecessor.right = None
                    k -= 1
                    if k == 0:
                        answer = current.val
                    current = current.right

        return answer

# Time:  O(n) — each edge is traversed at most twice to create and remove threads
# Space: O(1) — uses temporary right pointers instead of a stack or recursion
```

</details>
