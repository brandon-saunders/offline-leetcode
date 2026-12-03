# Preface: 226. Invert Binary Tree

> **Topic:** `trees` · **Difficulty:** Easy · **Core Pattern:** Recursive DFS (In-Place Child Pointer Swap)

---

## 1. Prerequisites & Core Concepts
### Structural Tree Recursion (DFS)
- **What it is:** A divide-and-conquer traversal over a binary tree where the same transformation is applied identically to every node and its left and right subtrees.
- **How it works:** A binary tree is defined recursively: a root node plus a left binary tree and a right binary tree. Mirroring the whole tree reduces to swapping `root.left` and `root.right` and recursively mirroring both subtrees. Because each subtree is independent, both preorder (swap, then recurse) and postorder (recurse, then swap) produce the exact same reflected tree.
- **Key operations & costs:**
  - Child pointer swap at a node (`root.left, root.right = ...`): `O(1)`
  - Visit every node once: `O(n)` time
  - Recursion call stack (or explicit stack for iterative DFS): `O(h)` auxiliary space, where `h` is the tree height (`O(log n)` balanced, `O(n)` skewed)
- **Python toolkit:** This problem uses only Python built-ins—no standard-library imports are needed.
  - **Simultaneous tuple assignment (`a, b = b, a`):** Evaluates the entire right-hand side before binding the left-hand side, swapping two child pointers cleanly without a temporary variable.
  - `is None`: Explicit base-case check for empty subtrees.
  - `list` (optional for iterative DFS): `.append()` and `.pop()` give an `O(1)` stack for an iterative swap-and-push loop.

---

## 2. Problem Reframing
- **In plain English:** Produce the horizontal mirror image of a binary tree by exchanging the left and right child pointers at *every* node in the tree, modifying the tree in place and returning its root.
- **Input → Output:** Given the `root` of a binary tree (0 to 100 nodes), return the same `root` reference after every node's left and right subtrees have been swapped. If `root` is `None`, return `None`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "At every node, the left and right subtrees exchange places" | Uniform local operation (`swap(left, right)`) repeated on every subtree → **recursive DFS** |
| 0 to 100 nodes, `-100 <= Node.val <= 100` | Node values are irrelevant (only pointers move); `O(n)` recursion easily fits stack limits; must handle empty tree (`0` nodes) |
| "Return the root of the binary tree after reflecting it" | In-place pointer mutation returning `root` (and returning `None` for empty subtrees) |

**What this rules out:**
- **Value-only swapping across levels:** Doesn't work cleanly on sparse/incomplete trees where one side has missing nodes (`null`), because entire *subtrees*—not just symmetric value pairs—must move across.
- **Inorder traversal (`left → swap → right`):** Breaks the invariant because swapping in the middle flips the already-inverted original left subtree into `node.right`, causing it to be inverted *twice* while the original right subtree is never inverted!

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Write two sequential assignments without saving a temporary reference:
  `root.left = invertTree(root.right)` followed by `root.right = invertTree(root.left)`.
- **Counterexample / Bottleneck:** Trace that buggy code on **Example 2**: `root = [2, 1, 3]`.
  - Line 1 sets `2.left = invertTree(3)` → now `2.left` points to node `3` (and the reference to node `1` is permanently lost!).
  - Line 2 runs `2.right = invertTree(2.left)` → inverts node `3` again and points `2.right` to `3` as well!
  - Result: `[2, 3, 3]` with both child pointers aliased to the same node `3` instead of `[2, 3, 1]`.
  - Using Python's simultaneous assignment `root.left, root.right = invertTree(root.right), invertTree(root.left)` (or saving a temporary variable) evaluates both original children before either pointer is overwritten.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Reflection is **compositional**: the mirror image of a tree `(val, L, R)` is simply `(val, mirror(R), mirror(L))`. You never need to match corresponding nodes across opposite sides of the tree—swapping locally at every node flips every level automatically.
- **State / Invariant:** Calling `invertTree(node)` guarantees that upon return, the entire subtree rooted at `node` is fully mirrored, and the return value is `node` itself (or `None` if `node is None`).
- **Transition / Progression:**
  - **Base case:** An empty tree (`None`) is its own mirror image → return `None`.
  - **Recursive step:** Recursively invert `node.right` and `node.left`, and simultaneously assign them to `node.left` and `node.right`, then return `node`. (Equivalently, swap `node.left` and `node.right` first, then recurse on both new children.)

---

## 6. Visual Dry Run
Trace on **Example 1**: `root = [4, 2, 7, 1, 3, 6, 9]` → expected output `[4, 7, 2, 9, 6, 3, 1]`.

```text
Input Tree:               After Inverting Subtrees & Swapping at Root:
      4                                 4
    /   \                             /   \
   2     7          =====>           7     2
  / \   / \                         / \   / \
 1   3 6   9                       9   6 3   1
```

```text
Step | Call       | RHS Evaluation (Python evaluates left→right)   | Binding at Node          | Returns
-----+------------+------------------------------------------------+--------------------------+--------
  1  | invert(4)  | needs invert(7), then invert(2)                | waiting…                 | —
  2  | invert(7)  | needs invert(9), then invert(6)                | waiting…                 | —
  3  | invert(9)  | invert(None), invert(None) → None, None        | 9.left=None, 9.right=None| node 9
  4  | invert(6)  | invert(None), invert(None) → None, None        | 6.left=None, 6.right=None| node 6
  5  | invert(7)  | received (9, 6)                                | 7.left = 9, 7.right = 6  | node 7
  6  | invert(2)  | invert(3)→3, invert(1)→1                       | 2.left = 3, 2.right = 1  | node 2
  7  | invert(4)  | received (7, 2)                                | 4.left = 7, 4.right = 2  | node 4
```

*Key decision at Step 5 & 7:* Simultaneous tuple assignment ensures both child subtrees are inverted from their original pointers before `left` and `right` are overwritten.

---

## 7. Implementation Blueprint
1. **Initialize / Base case:** If `root is None`, return `None` immediately.
2. **Main recursion (or iterative loop):**
   - *Recursive:* Simultaneously assign `root.left, root.right` to the results of inverting `root.right` and `root.left`.
   - *Iterative (optional):* Initialize `stack = [root]`; while `stack`, pop `node`, swap `node.left, node.right = node.right, node.left`, and push any non-null children.
3. **Update / Transition:** Every node's left and right pointers are exchanged exactly once, moving entire attached subtrees in `O(1)`.
4. **Finalize:** Return `root`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - **Empty tree (`[]`):** `root is None` returns `None` immediately without dereferencing `.left`/`.right`.
  - **Single-node tree (`[1]`):** Swaps `None` with `None` and returns `[1]`.
  - **Asymmetric / one-child nodes (`[1, 2]`):** `1.left` becomes `None` and `1.right` becomes `2` (`[1, null, 2]`). Do *not* skip swapping when one child is `None`!
- **Implementation traps:**
  - **Overwriting `root.left` before reading it:** Sequential assignment loses the original left subtree and aliases both pointers to the right subtree.
  - **Inorder swap (`invert(left)`, swap, `invert(right)`):** Re-inverts the original left subtree (now sitting in `root.right`) and completely skips the original right subtree. Stick to preorder or postorder.
  - **Forgetting to return `root`:** In Python, omitting `return root` returns `None`, wiping out the parent's reattached child pointers.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `100. Same Tree` | `run 100` | Same structural recursive DFS pattern over binary trees, but compares two trees node-by-node instead of mutating one. |
| `572. Subtree of Another Tree` | `run 572` | Composes structural tree recursion to check tree equality at every candidate subtree root. |
| `104. Maximum Depth of Binary Tree` | `run 104` | Classic single-pass recursive DFS sharing the same `None` base case and `O(h)` call stack. |
| `297. Serialize and Deserialize Binary Tree` | `run 297` | Reconstructs full binary tree pointer structure recursively while preserving exact left/right child positions. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why do preorder (`swap`, recurse left, recurse right) and postorder (recurse left, recurse right, `swap`) both work, whereas inorder (recurse left, `swap`, recurse right) fails?
2. What happens on `[2, 1, 3]` if you write `root.left = invertTree(root.right)` followed by `root.right = invertTree(root.left)` on separate lines?
3. What is the space complexity of recursive `invertTree` on a balanced tree vs. a completely skewed tree?

</details>
