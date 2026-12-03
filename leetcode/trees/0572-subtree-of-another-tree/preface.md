# Preface: 572. Subtree of Another Tree

> **Topic:** `trees` · **Difficulty:** Easy · **Core Pattern:** Tree DFS + Structural Equality Check

---

## 1. Prerequisites & Core Concepts
### Binary Tree Traversal & Lockstep Structural Comparison
- **What it is:** Two composable recursive DFS operations on binary trees: an *outer traversal* that visits every node in `root` as a candidate starting point, and an *inner lockstep traversal* (`is_same`) that walks two trees simultaneously to verify exact equality of both values and shape.
- **How it works:** Two binary trees are identical if and only if both roots are `None`, OR both are non-`None` with equal `.val` and recursively identical `.left` and `.right` subtrees. Wrapping this check inside an outer DFS over `root` tests every possible candidate subtree root and short-circuits as soon as a match is found.
- **Key operations & costs:**
  - Single structural equality check `is_same(a, b)`: `O(min(|a|, |b|))` time (at most `O(m)` where `m = |subRoot|`), `O(min(h_a, h_b))` stack space.
  - Outer DFS across all `n` nodes of `root`: `O(n)` candidate invocations, yielding `O(n · m)` worst-case time and `O(h_root + h_sub)` recursion stack space.
- **Python toolkit:**
  This solution uses only Python built-ins (`None` checks with `is None`, short-circuit boolean operators `and`/`or`, and recursion — or a built-in `list` as an explicit stack for iterative preorder serialization in the `O(n + m)` KMP bonus).
  - Always check `a is None and b is None` *before* `a is None or b is None` so matching leaves return `True` while mismatched shapes return `False`.
  - Short-circuit `or` in `isSubtree(root.left, subRoot) or isSubtree(root.right, subRoot)` immediately stops searching the right branch once a match is found on the left.

### Preorder Serialization + Linear Subarray Matching (Bonus `O(n + m)`)
- **What it is:** Flattening each binary tree into a sequence of tokens via preorder DFS with explicit null markers (`"#"`) for missing children, then searching for `subRoot`'s token list inside `root`'s token list using KMP (Knuth-Morris-Pratt).
- **How it works:** Preorder traversal with explicit null markers is injective — two trees produce identical token sequences if and only if they have the exact same values and structure. Every rooted subtree's tokens occupy a contiguous slice of the parent tree's preorder token list.
- **Key operations & costs:**
  - Preorder serialization with explicit stack: `O(n + m)` time, `O(n + m)` space.
  - KMP prefix-function (`lps`) build + linear scan: `O(n + m)` time, `O(m)` extra space.

---

## 2. Problem Reframing
- **In plain English:** Given a main binary tree `root` and a pattern binary tree `subRoot`, determine whether there exists *some* node `u` inside `root` whose entire downward subtree (including every descendant down to the leaves) is an exact structural and value clone of `subRoot`.
- **Input → Output:** Two nonempty `TreeNode` roots (`root` with `1..2000` nodes, `subRoot` with `1..1000` nodes) → `bool` (`True` if an exact matching subtree exists anywhere in `root`, including `root` itself; `False` otherwise).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "some node of `root`, together with **all** its descendants, has exactly the same values and left/right structure" | Requires exact subtree equality (not partial prefix matching) anchored at any node in `root` — classic "for every node, test `is_same`" pattern. |
| `root` has `≤ 2000` nodes and `subRoot` has `≤ 1000` nodes | `n · m ≤ 2 × 10^6`, so the clean `O(n · m)` DFS + `is_same` solution runs effortlessly within limits; `O(n + m)` serialization + KMP is a clean linear upgrade. |
| Node values range `-10^4..10^4` and are *not* guaranteed unique | Cannot stop searching `root` after the first node with `node.val == subRoot.val`; must continue recursing if `is_same` returns `False`. |

**What this rules out:**
- **Single-pass simultaneous DFS from `(root, subRoot)` alone:** A failed partial match partway down `root` does not rule out a valid match starting at a child inside that failed attempt, so one lockstep function without an outer root-enumeration loop misses valid subtrees.
- **Inorder/preorder comparison without null markers:** Different tree shapes can produce identical value sequences if missing children aren't recorded explicitly.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either (a) merge the search and equality check into a single recursive function that stops recursing once `node.val == subRoot.val`, or (b) serialize both trees into value lists/strings without null markers and check substring containment.
- **Counterexample / Bottleneck:**
  - **Stopping on first value match:** `root = [1, 1]` (`root.val = 1`, `root.left.val = 1`), `subRoot = [1]`. At `root`, `1 == 1` triggers an equality check that fails (`root.left` is `1` vs `None`). If you return `False` immediately instead of still checking `root.left`, you miss the valid match at `root.left`!
  - **Omitting null markers in serialization:** On Example 2 (`root = [3,4,5,1,2,null,null,null,null,0]`, `subRoot = [4,1,2]`), plain preorder without `#` gives `[3, 4, 1, 2, 0, 5]` and `[4, 1, 2]`. `[4, 1, 2]` appears contiguously, falsely returning `True` even though node `2` has an extra left child `0`.
  - **String concatenation without delimiters:** `root = [12]`, `subRoot = [2]`. Naive `"12"` contains `"2"`, falsely returning `True`. Storing tokens in a `list[str]` (or wrapping values with delimiters) eliminates this completely.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Decouple *where* a match starts from *whether* two trees match. Every subtree of `root` is uniquely determined by its root node `u`, so `subRoot` is a subtree of `root` if and only if `is_same(root, subRoot)` OR `isSubtree(root.left, subRoot)` OR `isSubtree(root.right, subRoot)`.
- **State / Invariant:**
  - `is_same(a, b)` guarantees it returns `True` iff the entire subtrees rooted at `a` and `b` have identical values and identical `None`/non-`None` child structure down to every leaf.
  - `isSubtree(node, subRoot)` guarantees it returns `True` iff `subRoot` equals the subtree rooted at `node` or at some descendant of `node`.
- **Transition / Progression:** At each non-`None` node in `root`, first test `is_same(node, subRoot)`. If `True`, propagate `True` immediately up the call stack. Otherwise, recursively search `node.left`, and only if that fails, search `node.right`. Reaching `None` in `root` means no candidate exists on that branch (`False`).

---

## 6. Visual Dry Run
Tracing **Example 1** (`root = [3,4,5,1,2]`, `subRoot = [4,1,2]`):

```text
root:        3            subRoot:    4
            / \                      / \
           4   5                    1   2
          / \
         1   2

Step | Outer node | Action / Call                  | Result & Decision
-----+------------+--------------------------------+-------------------------------------
  1  | 3          | is_same(3, 4) -> 3 != 4        | False -> recurse left into node 4
  2  | 4          | is_same(4, 4) -> 4 == 4        | Check children in lockstep:
     |            |   is_same(1, 1) -> 1 == 1      |   left(None,None)=T, right(None,None)=T -> True
     |            |   is_same(2, 2) -> 2 == 2      |   left(None,None)=T, right(None,None)=T -> True
     |            |   True and True                | True -> MATCH FOUND!
  3  | (done)     | Short-circuit `or`             | Return True (node 5 never visited)
```

Now contrast **Example 2** at step 2 (`root` has `2.left = 0`):
- `is_same(2, 2)` recurses on `is_same(0, None)` → one is `None` and the other isn't → returns `False`, rejecting candidate `4` and continuing to check nodes `1`, `2`, `0`, and `5`, ultimately returning `False`.

---

## 7. Implementation Blueprint
1. **Initialize:** Define a helper `is_same(a, b)` inside `isSubtree` (no extra containers needed for the baseline DFS).
2. **Helper `is_same(a, b)`:**
   - If both `a` and `b` are `None`, return `True`.
   - If exactly one is `None`, or `a.val != b.val`, return `False`.
   - Return `is_same(a.left, b.left) and is_same(a.right, b.right)`.
3. **Outer traversal `isSubtree(root, subRoot)`:**
   - Base case: if `root is None`, return `False` (since `subRoot` is nonempty, an empty tree cannot contain it).
   - If `is_same(root, subRoot)` is `True`, return `True`.
   - Otherwise return `isSubtree(root.left, subRoot) or isSubtree(root.right, subRoot)`.
4. **Optional `O(n + m)` upgrade:** Serialize both trees in preorder into token lists using `"#"` for every `None` child, build the KMP `lps` table on `subRoot`'s tokens, and scan `root`'s tokens in one linear pass.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `root` and `subRoot` are both single-node trees (`[1]` and `[1]` → `True`; `[1]` and `[2]` → `False`).
  - `subRoot` equals the entire `root` tree (`is_same(root, subRoot)` catches this immediately on the first call).
  - `subRoot` has more nodes than `root` (`is_same` rejects and recursion terminates cleanly at `None` leaves → `False`).
  - Skewed trees of 2000 nodes: Python's default recursion limit is ~1000, so if testing extreme skewed inputs locally, be aware recursion depth can reach `n = 2000` (the iterative preorder + KMP bonus avoids recursion depth limits altogether).
- **Implementation traps:**
  - **Calling `isSubtree` inside `is_same`:** Keep the two functions strictly separate. Once you start matching a candidate root, every child must align in lockstep — you cannot skip a level mid-match.
  - **Forgetting to check both `None` before one `None`:** Writing `if not a or not b: return False` first breaks leaf matching (`None` vs `None` should return `True`).
  - **Duplicate values in `root`:** Never write `if root.val == subRoot.val: return is_same(root, subRoot)` — if `is_same` is `False`, you still must search `root.left` and `root.right`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `100. Same Tree` | `run 100` | Exact `is_same` helper used here; 572 applies it at every candidate node of `root`. |
| `297. Serialize and Deserialize Binary Tree` | `run 297` | Uses the same preorder + null-marker serialization that makes 572's `O(n + m)` KMP bonus unambiguous. |
| `226. Invert Binary Tree` | `run 226` | Fundamental recursive tree structural traversal with clean `None` base cases. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is `if root.val == subRoot.val: return is_same(root, subRoot)` a bug, and what minimal input breaks it?
2. Why does the `O(n + m)` serialization approach *require* explicit `"#"` markers for `None` children and token separation?
3. What are the worst-case time and auxiliary space complexities of the DFS + `is_same` approach vs. Preorder Serialization + KMP?

</details>
