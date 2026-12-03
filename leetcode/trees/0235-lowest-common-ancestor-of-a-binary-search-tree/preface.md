# Preface: 235. Lowest Common Ancestor of a Binary Search Tree

> **Topic:** `trees` · **Difficulty:** Medium · **Core Pattern:** Iterative BST Split-Point Descent

---

## 1. Prerequisites & Core Concepts
### Binary Search Tree (BST) Ordering Property
- **What it is:** A binary tree where every node `u` acts as a value partition: every node in `u.left` has a value strictly less than `u.val`, and every node in `u.right` has a value strictly greater than `u.val` (given unique values).
- **How it works:** Because this ordering holds recursively at every node, any target value has a unique, deterministic search path from `root`. You never need to backtrack or explore both branches to locate a value—each comparison eliminates an entire half of the remaining tree.
- **Key operations & costs:**
  - Single-step directional move (`current.left` or `current.right`): `O(1)` time.
  - Root-to-node search along one path: `O(h)` time, where `h` is tree height (`O(log n)` balanced, `O(n)` skewed).
  - Iterative traversal pointer tracking: `O(1)` auxiliary space (no call stack).
- **Python toolkit:** No standard-library imports are required—only Python built-ins apply:
  - Tuple unpacking / ordering (`low, high = (p.val, q.val) if p.val < q.val else (q.val, p.val)`) normalizes the target range once so every loop step performs simple bound comparisons.
  - `is not None` checks pointer validity cleanly without triggering truthiness overhead.
  - Returning `current` directly returns the existing `TreeNode` object reference as required (not `current.val` or a new node).

---

## 2. Problem Reframing
- **In plain English:** Given a BST and two distinct nodes `p` and `q` guaranteed to exist inside it, find the deepest node whose subtree contains both `p` and `q`. A node counts as its own descendant, so one target can be the ancestor of the other.
- **Input → Output:** Root node `root` plus node references `p` and `q` → the existing `TreeNode` object that is their lowest common ancestor. Because `p` and `q` are guaranteed to exist in the BST, a valid ancestor always exists.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "binary search tree" with unique node values | Ordering lets you decide left vs. right in `O(1)` per level without searching both subtrees. |
| Up to `10^5` nodes, `-10^9 <= Node.val <= 10^9` | An `O(h)` path descent easily clears time limits; iterative descent avoids `O(n)` recursion-depth risk on skewed trees. |
| "deepest node whose subtree contains both" + "node counts as its own descendant" | Equivalent to the **first** (shallowest) node along the root descent where `p` and `q` no longer belong to the same strict child subtree. |

**What this rules out:**
- **General binary tree postorder DFS (`O(n)`):** Works functionally, but throws away the BST ordering and visits up to all `10^5` nodes instead of a single root-to-split path.
- **Storing root-to-`p` and root-to-`q` ancestor lists (`O(h)` space):** Unnecessary because both paths are identical up to the split point and can be traced simultaneously with one pointer.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either run general binary tree LCA (recursing into both left and right subtrees at every node), or descend recursively without thinking about skewed trees, or forget that `p` and `q` can be given in either value order (`p.val > q.val`).
- **Counterexample / Bottleneck:**
  - *Ignoring BST ordering:* On a balanced BST with `n = 100,000` nodes, general DFS visits all `100,000` nodes (`O(n)`), whereas BST descent visits at most `~17` nodes (`O(log n)`).
  - *Assuming `p.val < q.val`:* On `root = [6, 2, 8]`, `p = 8`, `q = 2`, checking `if p.val <= current.val <= q.val` evaluates `8 <= 6 <= 2` (`False`) and fails to recognize `6` as the split point unless you normalize `(low, high)` or check both directions explicitly.
  - *Recursive stack risk:* On a right-skewed chain of `10^5` nodes, recursive BST search uses `O(n)` call frames and can hit Python's default recursion limit (`1000`), while iterative descent runs in `O(1)` space.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Both `p` and `q` follow the exact same search path from `root` until the very first node where their paths diverge—or where the path lands directly on `p` or `q`. That exact node is the lowest common ancestor.
- **State / Invariant:** Normalize `low = min(p.val, q.val)` and `high = max(p.val, q.val)`. At the start of every iteration, `current` is a common ancestor of both `p` and `q` (both targets lie within `current`'s subtree).
- **Transition / Progression:**
  - If `current.val < low`, then both `low` and `high` are strictly greater than `current.val`, so both targets must live in `current.right`; step right to get a deeper common ancestor.
  - If `current.val > high`, then both `low` and `high` are strictly smaller than `current.val`, so both targets must live in `current.left`; step left to get a deeper common ancestor.
  - Otherwise, `low <= current.val <= high`. Neither child subtree can hold both targets: either `low < current.val < high` (targets split left and right), or `current.val` equals `low` or `high` (one target is an ancestor of the other). Thus `current` is guaranteed to be the deepest common ancestor.

---

## 6. Visual Dry Run
Tree from Examples 1 & 2:
```text
          6
        /   \
       2     8
      / \   / \
     0   4 7   9
        / \
       3   5
```

**Trace A — Example 1 (`p = 2, q = 8` → `low = 2, high = 8`):**
```text
Step | current | Comparison with [2, 8] | Action
-----+---------+------------------------+----------------------------------------
  1  |    6    | 2 <= 6 <= 8            | Split! 2 is left, 8 is right -> return 6
```

**Trace B — Example 2 (`p = 2, q = 4` → `low = 2, high = 4`):**
```text
Step | current | Comparison with [2, 4] | Action
-----+---------+------------------------+----------------------------------------
  1  |    6    | 6 > 4 (high)           | Both targets in left subtree -> go left
  2  |    2    | 2 <= 2 <= 4            | current == p (ancestor of q) -> return 2
```

Notice how one unified condition (`low <= current.val <= high`) handles both the true split case (Trace A) and the ancestor-descendant case (Trace B) without extra branching.

---

## 7. Implementation Blueprint
1. **Initialize:** Extract `low` and `high` by ordering `p.val` and `q.val` so `low < high`. Set pointer `current = root`.
2. **Main loop:** Loop while `current` is not `None`.
3. **Update / Transition:**
   - If `current.val < low`, advance `current` to `current.right`.
   - Else if `current.val > high`, advance `current` to `current.left`.
   - Else (`low <= current.val <= high`), immediately return `current`.
4. **Finalize:** Since `p` and `q` are guaranteed to exist in the BST, the loop always terminates via the `else` branch; defensively raise an error (or return `None`) if the loop ever exits.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Minimum 2-node tree (`root = [2, 1], p = 2, q = 1`): `low = 1, high = 2`; `root.val = 2` satisfies `1 <= 2 <= 2` on step 1 and returns `root`.
  - Unordered arguments (`p.val > q.val`): Always normalize `low, high` before comparing.
  - Negative values down to `-10^9`: Standard integer comparison handles negative bounds identically—never assume values are non-negative.
  - Skewed tree of `10^5` nodes: Iterative `while` loop guarantees `O(1)` space and avoids stack overflow.
- **Implementation traps:**
  - Returning `current.val` instead of the `TreeNode` reference `current`.
  - Using strict inequalities (`low < current.val < high`) for the stop condition—that misses the case where `p` is an ancestor of `q` (or vice versa) and steps past the answer!
  - Comparing `p` and `q` directly (`p < q`) instead of `p.val` and `q.val` (`TreeNode` objects are not orderable in Python).

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `236. Lowest Common Ancestor of a Binary Tree` | Not in repo | Same LCA definition without BST ordering—forces an `O(n)` postorder DFS across both subtrees. |
| `1650. Lowest Common Ancestor of a Binary Tree III` | Not in repo | General binary tree where nodes have `parent` pointers but no `root`—solved via two-pointer intersection like linked lists. |
| `98. Validate Binary Search Tree` | `run 98` | Reinforces the exact global BST subtree-ordering invariant that makes split-point pruning valid here. |
| `230. Kth Smallest Element in a BST` | `run 230` | Another problem exploiting BST structure, using inorder traversal rather than value-guided descent. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does the first node with `min(p.val, q.val) <= current.val <= max(p.val, q.val)` guarantee the *lowest* common ancestor, including when `p` is an ancestor of `q`?
2. What breaks if you use strict inequalities (`low < current.val < high`) for the stopping condition?
3. Why is the iterative BST descent preferred over the recursive BST descent when `n` can reach `10^5`?

</details>
