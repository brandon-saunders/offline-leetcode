# Preface: 105. Construct Binary Tree from Preorder and Inorder Traversal

> **Topic:** `trees` · **Difficulty:** Medium · **Core Pattern:** Divide-and-Conquer DFS + Inorder Index Hash Map

---

## 1. Prerequisites & Core Concepts
### Tree Traversals (Preorder & Inorder)
- **What it is:** Two complementary linear projections of a binary tree:
  - **Preorder (`root → left → right`):** Always exposes the root of any subtree first.
  - **Inorder (`left → root → right`):** Places every node in the left subtree strictly before the root and every node in the right subtree strictly after it.
- **How it works:** Neither traversal alone uniquely determines a binary tree, but together (with unique node values) they do: `preorder` tells you **which** value is the root, and `inorder` tells you **where** that root splits the remaining elements into left and right subtrees.
- **Key operations & costs:**
  - Advancing a preorder cursor: `O(1)` per node
  - Narrowing an `[in_left, in_right]` subarray via indices (no slicing): `O(1)` per recursive call
  - Full reconstruction: `O(n)` time, `O(n)` auxiliary space (hash map + `O(h)` call stack)

### Hash Map for `O(1)` Root Splitting
- **What it is:** A dictionary mapping each value in `inorder` to its array index before recursion begins.
- **How it works:** Eliminates repeated linear scans (`inorder.index(root_val)`) inside the recursion, reducing per-node split work from `O(n)` to `O(1)`.
- **Python toolkit:** This problem uses pure Python built-ins—no standard-library imports are needed:
  - `dict` comprehension with `enumerate(inorder)` builds the value-to-index table in one `O(n)` pass.
  - `nonlocal` inside a nested helper function lets a single integer `pre_idx` cursor advance cleanly across recursive calls without slicing `preorder`.
  - For the bonus `O(h)`-space iterative approach, a Python `list` acts as an explicit ancestor stack (`append` / `pop` in `O(1)`).

---

## 2. Problem Reframing
- **In plain English:** Given the `preorder` and `inorder` traversal arrays of the same binary tree with all distinct node values, rebuild the exact `TreeNode` structure and return its root.
- **Input → Output:** Two integer lists `preorder` and `inorder` of equal length `n` (`1 <= n <= 3000`) containing the same unique values → return the `root` (`TreeNode | None`) of the reconstructed binary tree.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Preorder... and Inorder... of the same binary tree" | Preorder supplies roots sequentially; inorder partitions left vs. right subtrees around each root. |
| "node values are unique" | Each value maps to a **unique** index in `inorder`, making a `val → index` hash map unambiguous and exact. |
| `1 <= len(preorder) <= 3000` | An `O(n^2)` slicing/searching solution could do ~`4.5 × 10^6` operations and allocate `O(n^2)` slice memory on skewed trees; index bounds + hash map achieves clean `O(n)` time and `O(n)` space. |

**What this rules out:**
- **BST value-bound construction:** The tree is a general binary tree, not a BST—you cannot decide left vs. right by comparing node values (`<` or `>`).
- **Preorder + Postorder reconstruction:** Without `inorder`, a node with only one child cannot distinguish whether that child is left or right.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Take `root_val = preorder[0]`, call `mid = inorder.index(root_val)`, and recurse on sliced subarrays `preorder[1 : mid + 1]`, `inorder[:mid]` and `preorder[mid + 1 :]`, `inorder[mid + 1 :]`.
- **Counterexample / Bottleneck:**
  - Consider a left-skewed chain of `n = 3000` nodes: `preorder = [1, 2, 3, ..., 3000]` and `inorder = [3000, ..., 3, 2, 1]`.
  - At step 1, `inorder.index(1)` scans all `3000` elements and slicing copies ~`3000` elements; at step 2, `2999`; and so on. Total work is `n(n + 1) / 2 ≈ 4.5 × 10^6` operations and `O(n^2)` temporary slice allocations.
  - **Logic trap once optimized with a shared `pre_idx` cursor:** Recursing on `root.right` before `root.left` breaks the cursor! On `preorder = [3,9,20,15,7]`, `inorder = [9,3,15,20,7]`, after consuming `3`, `preorder[1]` is `9` (which belongs to the left range `[0, 0]`). Building right first (`[2, 4]`) would erroneously place `9` as `3.right`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** You never need to compute or slice the `preorder` subarray boundaries at all. If you always construct the **left** subtree completely before the **right** subtree, a single forward pointer `pre_idx` naturally lands on the exact root of every subtree just as recursion reaches it!
- **State / Invariant:**
  - `inorder_idx[val]` gives the exact position of `val` in `inorder`.
  - A call `build(in_left, in_right)` constructs the subtree whose nodes occupy `inorder[in_left .. in_right]` (inclusive).
  - At entry to any non-empty `build(in_left, in_right)` call, `preorder[pre_idx]` is guaranteed to be the root of that exact subtree.
- **Transition / Progression:**
  - When `in_left > in_right`, the subtree is empty → return `None` without touching `pre_idx`.
  - Otherwise, consume `root_val = preorder[pre_idx]`, increment `pre_idx`, look up `mid = inorder_idx[root_val]`, build `root.left = build(in_left, mid - 1)` **first**, then `root.right = build(mid + 1, in_right)`.
  - *(Bonus insight: An explicit stack of ancestors + an `in_idx` pointer eliminates both recursion and the hash map, descending left while `stack[-1].val != inorder[in_idx]` and popping completed ancestors to attach a right child.)*

---

## 6. Visual Dry Run
Input: `preorder = [3, 9, 20, 15, 7]`, `inorder = [9, 3, 15, 20, 7]`
Map: `inorder_idx = {9: 0, 3: 1, 15: 2, 20: 3, 7: 4}`

```text
Step | Call          | pre_idx | Root Picked | mid | Action / Return
-----+---------------+---------+-------------+-----+-----------------------------------------------
 1   | build(0, 4)   | 0 -> 1  | 3           | 1   | Create Node(3); recurse LEFT build(0, 0) first
 2   | build(0, 0)   | 1 -> 2  | 9           | 0   | Create Node(9); left(0,-1)=None, right(1,0)=None -> Node(9)
 3   | build(2, 4)   | 2 -> 3  | 20          | 3   | Back at 3: recurse RIGHT; Create Node(20); recurse LEFT(2,2)
 4   | build(2, 2)   | 3 -> 4  | 15          | 2   | Create Node(15); left(2,1)=None, right(3,2)=None -> Node(15)
 5   | build(4, 4)   | 4 -> 5  | 7           | 4   | Back at 20: recurse RIGHT; Create Node(7); L/R=None -> Node(7)
 6   | unwind        | 5       | -           | -   | Node(20) links (15, 7); Node(3) links (9, 20) -> return Node(3)
```

Key decision at Step 1: `pre_idx` advances only once per non-empty call, and building `[0, 0]` completely before `[2, 4]` ensures `preorder[1] = 9` goes left and `preorder[2] = 20` is ready for the right subtree.

---

## 7. Implementation Blueprint
1. **Initialize:** Build `inorder_idx` mapping each value in `inorder` to its index. Set a shared cursor `pre_idx = 0`.
2. **Base case:** Define `build(in_left, in_right)`. If `in_left > in_right`, return `None`.
3. **Consume & split:** Read `root_val = preorder[pre_idx]`, increment `pre_idx` by `1`, create `TreeNode(root_val)`, and fetch `mid = inorder_idx[root_val]`.
4. **Recurse in preorder sequence:** Assign `root.left = build(in_left, mid - 1)` **first**, then `root.right = build(mid + 1, in_right)`, and return `root`.
5. **Finalize:** Kick off and return `build(0, len(inorder) - 1)`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single-node tree (`preorder = [-1], inorder = [-1]`): `mid = 0`, both child ranges `(0, -1)` and `(1, 0)` hit `in_left > in_right` and return `None`.
  - Completely left-skewed or right-skewed trees (`n = 3000`): valid; watch recursion depth in Python (or use the iterative stack approach from `solution.md` for `O(h)` space and zero recursion overhead).
  - Negative node values (`-3000 <= val <= 3000`): safe since `inorder_idx` is a hash map, not an array indexed by value.
- **Implementation traps:**
  - **Wrong recursion order:** Calling `build` on the right range before the left range silently corrupts the tree because `pre_idx` walks `root → left → right`.
  - **Inclusive vs. exclusive bounds:** Using `in_left >= in_right` instead of `in_left > in_right` drops every leaf node when bounds are inclusive `[in_left, in_right]`.
  - **Forgetting `nonlocal pre_idx`:** Reassigning `pre_idx += 1` inside a nested function without `nonlocal` raises `UnboundLocalError` in Python.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `106. Construct Binary Tree from Inorder and Postorder Traversal` | Not in repo | Exact mirror image: consumes `postorder` backward (`post_idx = n - 1`) and must build the **right** subtree before the left. |
| `297. Serialize and Deserialize Binary Tree` | `run 297` | Reconstructs a binary tree from a single preorder stream by encoding explicit `null` markers instead of pairing with an `inorder` array. |
| `230. Kth Smallest Element in a BST` | `run 230` | Relies on the same inorder left-root-right ordering property, leveraging it for sorted traversal rather than tree splitting. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why can we reconstruct the tree with a single `pre_idx` integer instead of passing `pre_left` and `pre_right` bounds?
2. What breaks if you recurse on `root.right` before `root.left` when using a shared `pre_idx` cursor?
3. How do the `inorder_idx` hash map and `[in_left, in_right]` bounds reduce time complexity from `O(n^2)` to `O(n)`?

</details>
