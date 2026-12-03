# Preface: 110. Balanced Binary Tree

> **Topic:** `trees` · **Difficulty:** Easy · **Core Pattern:** Bottom-Up Postorder DFS with Sentinel Propagation

---

## 1. Prerequisites & Core Concepts
### Postorder DFS with Packed Return State (Height or Sentinel)
- **What it is:** A bottom-up tree traversal where each recursive call returns a single integer serving dual duty: a non-negative **height** (`>= 0`) when the subtree is balanced, or `-1` as an **error sentinel** when any node inside that subtree violates height balance.
- **How it works:** Instead of computing subtree heights in one pass and verifying balance in another (which re-traverses lower nodes repeatedly), postorder DFS computes each node's height *once* and checks `abs(left - right) <= 1` on the way back up.
- **Key operations & costs:**
  - Check sentinel (`== -1`) and height difference (`abs(left - right) > 1`): `O(1)` per node
  - Combine heights (`1 + max(left, right)`): `O(1)` per node
  - Full tree check: `O(n)` time, `O(h)` recursion stack space (`O(log n)` balanced, `O(n)` skewed)
- **Python toolkit:** This problem uses pure Python built-ins—no standard-library imports are needed:
  - `abs(left - right)` measures the height gap in `O(1)`.
  - `max(left, right)` propagates the taller child's height upward.
  - Using `-1` as an integer sentinel avoids allocating `(bool, int)` tuples at every stack frame while cleanly short-circuiting the moment an imbalance is found.

---

## 2. Problem Reframing
- **In plain English:** Verify that at **every single node** in the tree (not just the root), the heights of its left and right subtrees differ by at most `1`. An empty tree is vacuously balanced.
- **Input → Output:** Given `root` (`TreeNode | None`) of a binary tree with `0` to `5000` nodes, return `True` if every node is height-balanced and `False` otherwise.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "At **every** node, the heights of its left and right subtrees must differ by at most one" | Every node needs both children's heights *and* both children's validity—classic bottom-up postorder aggregation. |
| `0 <= n <= 5000` nodes | Naive top-down height recomputation is `O(n^2)` (~`1.25 × 10^7` visits on skewed trees); bottom-up postorder solves it in a single `O(n)` pass. |
| Failure at *any* single node invalidates the entire tree | Short-circuiting with a `-1` sentinel lets you abandon remaining subtrees immediately once an imbalance appears. |

**What this rules out:**
- **Root-only height comparison:** Two subtrees of equal total height can each be wildly unbalanced internally.
- **Top-down recursion calling a separate `height()` helper:** Re-visits every descendant at every ancestor level, wasting `O(n^2)` time.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Two common traps appear:
  1. **Top-down double recursion (performance trap):** At each node, call `height(node.left)` and `height(node.right)`, check `abs(L - R) <= 1`, and then recursively call `isBalanced(node.left)` and `isBalanced(node.right)`.
  2. **Checking balance only at `root` (correctness trap):** Computing `abs(maxDepth(root.left) - maxDepth(root.right)) <= 1` and forgetting inner nodes.
- **Counterexample / Bottleneck:**
  - **Performance bottleneck:** On a tree of `5000` nodes where every level triggers `height()` down the remaining chain (or a deep balanced-looking prefix with repeated scans), each of the `n` nodes re-measures its descendants, yielding `O(n log n)` on balanced trees and `O(n^2)` in the worst case.
  - **Correctness counterexample for root-only check:** Consider `root = [1, 2, 2, 3, null, null, 3, 4, null, null, 4]`:
    - `L(2)` has a left chain `3 → 4` (height `2`) and empty right child (height `0`) → `|2 - 0| = 2 > 1` (**unbalanced!**).
    - `R(2)` has empty left child (height `0`) and right chain `3 → 4` (height `2`) → `|0 - 2| = 2 > 1` (**unbalanced!**).
    - Yet at `root(1)`, both subtrees have height `3` (`|3 - 3| = 0 <= 1`), so a root-only check wrongly returns `True`!

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Height and balance are computed from the exact same children. If your DFS returns `-1` to mean "already broken" and a non-negative integer `>= 0` to mean "balanced with this exact height," a single postorder pass computes both at once with zero redundant work.
- **State / Invariant:**
  - `check(node)` returns:
    - `0` if `node is None`,
    - `-1` if `node`'s subtree contains **any** unbalanced node,
    - `1 + max(left, right)` (strictly `>= 1`) if `node`'s entire subtree is height-balanced.
- **Transition / Progression:**
  - Recurse left first; if `left == -1`, return `-1` immediately (don't even inspect `node.right`!).
  - Recurse right; if `right == -1`, return `-1` immediately.
  - Check `abs(left - right) > 1`; if violated, return `-1`, else return `1 + max(left, right)`.

---

## 6. Visual Dry Run
Input (Example 2): `root = [1, 2, 2, 3, 3, null, null, 4, 4]`

```text
Tree:
          1
         / \
        2   2
       / \
      3   3
     / \
    4   4

Bottom-Up Postorder Trace:
Step | Node        | Left | Right | |L - R| | Return Value | Note
-----+-------------+------+-------+---------+--------------+----------------------------------
 1   | 4 (LLL)     | 0    | 0     | 0       | 1            | Leaf: balanced, height 1
 2   | 4 (LLR)     | 0    | 0     | 0       | 1            | Leaf: balanced, height 1
 3   | 3 (LL)      | 1    | 1     | 0       | 2            | Balanced, height 1 + max(1,1) = 2
 4   | 3 (LR)      | 0    | 0     | 0       | 1            | Leaf: balanced, height 1
 5   | 2 (L)       | 2    | 1     | 1       | 3            | Still balanced (|2 - 1| <= 1), height 3
 6   | 2 (R)       | 0    | 0     | 0       | 1            | Leaf: balanced, height 1
 7   | 1 (root)    | 3    | 1     | 2 > 1   | -1           | Key decision: imbalance detected -> -1
```

Final check: `check(root) != -1` evaluates to `False`. *(Note: If node `2 (L)` had returned `-1`, step 6 would have been skipped entirely via early exit.)*

---

## 7. Implementation Blueprint
1. **Define helper:** Write a nested function `check(node)` that returns an integer height (`>= 0`) or `-1`.
2. **Base case:** If `node` is `None`, return `0`.
3. **Left & right checks with early exit:**
   - Compute `left = check(node.left)`; if `left == -1`, immediately return `-1`.
   - Compute `right = check(node.right)`; if `right == -1`, immediately return `-1`.
4. **Local balance test:** If `abs(left - right) > 1`, return `-1`; otherwise return `1 + max(left, right)`.
5. **Finalize:** Return `check(root) != -1`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Empty tree (`root = None`, Example 3): `check(None)` returns `0`, and `0 != -1` correctly yields `True`.
  - Single-node tree (`[1]`): `left = 0, right = 0`, returns `1 != -1` → `True`.
  - Deeply unbalanced skewed chain (`1 → 2 → 3 → ...`): caught as soon as postorder unwinds two levels from the leaf (`|2 - 0| = 2`), propagating `-1` straight up.
- **Implementation traps:**
  - **Forgetting to check `left == -1` / `right == -1` before computing `abs(left - right)`:** If `left = -1` and `right = 0`, `abs(-1 - 0) == 1 <= 1` would accidentally *heal* an unbalanced subtree and return `1 + max(-1, 0) = 1`! Always propagate `-1` first.
  - **Confusing `-1` sentinel with `0`:** `0` is a legitimate height (empty subtree), so never use `0` or `False` as the unbalanced sentinel.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `104. Maximum Depth of Binary Tree` | `run 104` | The building block for 110: computes pure bottom-up subtree height without the balance constraint or `-1` sentinel. |
| `543. Diameter of Binary Tree` | `run 543` | Same single-pass bottom-up height DFS pattern, except it updates a nonlocal maximum (`left + right`) instead of short-circuiting on a violation. |
| `124. Binary Tree Maximum Path Sum` | `run 124` | Another bottom-up postorder DFS where each node returns one metric upward while evaluating a two-branch condition locally. |
| `98. Validate Binary Search Tree` | `run 98` | Contrasts cleanly with 110: checks a global property at every node, but passes valid value bounds **top-down** rather than heights **bottom-up**. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is top-down `abs(height(left) - height(right)) <= 1` with recursive calls `O(n^2)` in the worst case, while bottom-up postorder is `O(n)`?
2. What bug occurs if you forget to check `if left == -1: return -1` before evaluating `abs(left - right) > 1`?
3. Can you construct a small tree where `root`'s left and right subtrees have the exact same height, yet the tree is NOT balanced?

</details>
