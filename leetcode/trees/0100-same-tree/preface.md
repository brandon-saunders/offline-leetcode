# Preface: 100. Same Tree

> **Topic:** `trees` · **Difficulty:** Easy · **Core Pattern:** Simultaneous Lockstep Tree Traversal (DFS)

---

## 1. Prerequisites & Core Concepts

### Simultaneous (Lockstep) Binary Tree DFS
- **What it is:** Traversing two trees at the exact same time by pairing corresponding nodes `(a, b)`—starting at `(p, q)`—and stepping left together `(a.left, b.left)` and right together `(a.right, b.right)`.
- **How it works:** Two binary trees are identical if and only if their roots match (both `None`, or both non-`None` with equal `.val`), their left subtrees are identical, and their right subtrees are identical. This recursive definition translates directly into a top-down DFS (recursive or explicit stack of node pairs) that short-circuits on the very first mismatch.
- **Key operations & costs:**
  - Visiting each corresponding pair `(a, b)`: `O(1)` work per pair.
  - Total time: `O(min(n, m))` because traversal halts as soon as one tree ends or differs from the other (worst case `O(n)` when identical).
  - Auxiliary space: `O(min(h_p, h_q))` for the call stack or explicit pair stack (`O(log n)` balanced, `O(n)` skewed).
- **Python toolkit:** Uses Python built-ins only (no stdlib imports needed).
  - Identity comparison `p is q`: when you already know `p is None or q is None`, returning `p is q` concisely returns `True` if both are `None` and `False` if only one is `None`.
  - Boolean short-circuiting with `and`: `self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)` skips the right subtree completely if the left subtree already failed.
  - For the iterative version: a `list` of tuples `pairs = [(p, q)]` using `pairs.pop()` and `pairs.append((...))`.

---

## 2. Problem Reframing
- **In plain English:** Given the roots of two binary trees, determine whether they have the exact same branching shape (left vs. right children) and the exact same integer value at every corresponding position.
- **Input → Output:** Given `p: TreeNode | None` and `q: TreeNode | None` (0 to 100 nodes each, values in `[-10^4, 10^4]`), return `True` if they are structurally and value-wise identical, or `False` otherwise.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "same child structure and the same value at every corresponding node" | Need position-by-position comparison of pairs `(a, b)`, preserving left vs. right child slots. |
| "Each tree has 0 to 100 nodes" | Either tree can be empty (`None`); recursion depth is at most 100, well within Python's stack limit. |
| Output is a single boolean | Short-circuiting DFS can exit on the first structural or value difference without exploring the rest of the trees. |

**What this rules out:**
- **Comparing raw traversal value lists (without null markers):** Two differently shaped trees can share the exact same preorder or inorder value list.
- **Sorting or hashing node values alone:** Ignores parent-child relationships and left-vs-right placement.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Traverse `p` and `q` separately (e.g., collect preorder or inorder values into two lists) and compare `list_p == list_q`.
- **Counterexample / Bottleneck:**
  - Look at Example 2: `p = [1, 2]` (root `1`, **left** child `2`) vs. `q = [1, null, 2]` (root `1`, **right** child `2`).
  - A standard preorder traversal without `None` markers produces `[1, 2]` for **both** trees, falsely returning `True`!
  - Similarly, for inorder traversal without `None` markers, `p = [1, 2]` (left child `2`) and `q = [2, null, 1]` (root `2`, right child `1`) both yield `[2, 1]`.
  - Even if you serialize with `None` markers, that allocates `O(n + m)` extra space and scans both entire trees even when the roots already differ—whereas lockstep DFS uses `O(min(h_p, h_q))` space and stops immediately on the first mismatch.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Tree equality is inherently inductive: two subtrees rooted at `a` and `b` are identical **iff** the current pair `(a, b)` matches AND `(a.left, b.left)` are identical AND `(a.right, b.right)` are identical.
- **State / Invariant:**
  - Every recursive call `isSameTree(a, b)` (or every pair popped from the explicit stack) represents two nodes occupying the **exact same root-to-node path** (same sequence of `L`/`R` turns) in `p` and `q`.
  - Base cases partition all `None` combinations cleanly into two outcomes:
    1. Both `None` → branch matches (`True` / continue).
    2. Exactly one `None` → structural mismatch (`False` immediately).
- **Transition / Progression:**
  - Once both `a` and `b` are confirmed non-`None` and `a.val == b.val`, advance in lockstep to both `(a.left, b.left)` and `(a.right, b.right)`. Both must succeed for the subtree pair to match.

---

## 6. Visual Dry Run
Trace lockstep recursive DFS on Example 1 (`p = [1, 2, 3]`, `q = [1, 2, 3]`):

```text
    p:   1          q:   1
        / \             / \
       2   3           2   3
```

```text
Step | Call (a, b)      | Null check     | Value check | Result / Next action
-----+------------------+----------------+-------------+------------------------------------
  1  | (p:1, q:1)       | neither None   | 1 == 1 (OK) | recurse left (2, 2), then right
  2  | (p:2, q:2)       | neither None   | 2 == 2 (OK) | recurse left (None, None)
  3  | (None, None)     | both None      | —           | return True
  4  | (None, None)     | both None      | —           | return True -> (2, 2) returns True
  5  | (p:3, q:3)       | neither None   | 3 == 3 (OK) | recurse left & right (both None)
  6  | (None, None) x2  | both None      | —           | return True -> (3, 3) returns True
  7  | (p:1, q:1)       | —              | —           | True and True -> return True
```

Contrast with Example 2 (`p = [1, 2]`, `q = [1, null, 2]`):
- Call 1: `(1, 1)` matches → recurse left to `(p:2, q:None)`.
- Call 2: one is `None`, one is `2` (`a is b` is `False`) → immediately returns `False`, short-circuiting before ever visiting the right children.

---

## 7. Implementation Blueprint
1. **Base case (null check):** If either `p` is `None` or `q` is `None`, return `p is q` (`True` only when both are `None`, `False` if exactly one is `None`).
2. **Value check:** If `p.val != q.val`, return `False` immediately.
3. **Lockstep recursion:** Recursively check both the left pair `(p.left, q.left)` and the right pair `(p.right, q.right)`, combining their results with logical `and`.
4. **Iterative alternative (stack):** Initialize `pairs = [(p, q)]`; while `pairs` is non-empty, pop `(a, b)`, apply the same null and value checks (continuing when both are `None`, returning `False` on any mismatch), and push `(a.right, b.right)` and `(a.left, b.left)`. Return `True` if the stack empties without mismatch.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Both trees empty (`p = None, q = None`): must return `True`.
  - One tree empty, one non-empty (`p = [1], q = []`): must return `False`.
  - Single-node trees with same or different values (`[0]` vs `[0]`, `[0]` vs `[1]`).
  - Trees with duplicate values placed differently (Example 3: `[1, 2, 1]` vs `[1, 1, 2]`): must return `False`.
- **Implementation traps:**
  - Accessing `p.val` before checking whether `p` or `q` is `None` → raises `AttributeError`.
  - Writing `if p is None and q is None: return True` and forgetting the asymmetric case (`p is None or q is None: return False`) before comparing `.val`.
  - In the iterative version, returning `True` immediately when `a is None and b is None` instead of `continue`—that exits early before checking remaining pairs still on the stack!
  - Checking `p == q` instead of `p.val == q.val`: `TreeNode` instances compare by object identity in Python, so two distinct trees with identical values have `p != q`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `572. Subtree of Another Tree` | `run 572` | Directly uses `Same Tree` as a helper to test whether `subRoot` matches the subtree rooted at any node of `root`. |
| `226. Invert Binary Tree` | `run 226` | Same structural recursive DFS template on a binary tree, but mutates left/right children instead of comparing two trees. |
| `104. Maximum Depth of Binary Tree` | `run 104` | Same bottom-up binary tree recursion shape, aggregating integer heights instead of boolean equality. |
| `297. Serialize and Deserialize Binary Tree` | `run 297` | Shows how to encode tree structure unambiguously (using null markers) if you ever *do* convert a tree into a flat sequence. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does comparing plain preorder or inorder value lists fail to test whether two binary trees are identical?
2. Why is the time complexity `O(min(n, m))` instead of `O(n + m)`?
3. In an iterative stack implementation, what bug occurs if you `return True` when popping `(None, None)` instead of `continue`?

</details>
