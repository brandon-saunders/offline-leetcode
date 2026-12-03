# Preface: 230. Kth Smallest Element in a BST

> **Topic:** `trees` · **Difficulty:** Medium · **Core Pattern:** Iterative Inorder Traversal with Early Exit

---

## 1. Prerequisites & Core Concepts
### Binary Search Tree (BST) Inorder Traversal
- **What it is:** A depth-first walk (`Left → Node → Right`) that visits every node of a BST in strictly ascending order of value.
- **How it works:** Because every value in `node.left` is smaller than `node.val` and every value in `node.right` is larger, the `k`-th node visited during an inorder traversal is guaranteed to be the `k`-th smallest element (1-indexed).
- **Key operations & costs:**
  - Descending the initial left spine to the minimum element: `O(h)` (`h` = tree height)
  - Stepping through the first `k` inorder nodes: `O(h + k)` total time (worst-case `O(n)`)
  - Explicit stack space: `O(h)` (`O(log n)` balanced, `O(n)` skewed)

### Explicit Stack for Early Termination
- **What it is:** A manual LIFO stack holding ancestors along the current root-to-node path, simulating recursion so the loop can `return` immediately once `k` hits `0`.
- **How it works:** Push nodes while walking `.left` until `None`, pop the top node (the next smallest element), decrement `k`, return if `k == 0`, and otherwise shift `current` to the popped node's `.right` child to repeat.
- **Python toolkit:** This problem relies only on Python built-ins—no standard-library imports are needed.
  - `list` as a stack: `.append(node)` and `.pop()` operate in `O(1)` time.
  - `is not None`: Explicit null check for tree pointers in the descent loop.

---

## 2. Problem Reframing
- **In plain English:** Given a Binary Search Tree and a 1-based rank `k`, find the `k`-th smallest value in the tree without wasting time or memory sorting or traversing parts of the tree beyond rank `k`.
- **Input → Output:** Given `root` (a valid BST with `n` nodes, `1 <= k <= n <= 10^4`) and integer `k`, return the integer value at 1-based sorted rank `k`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Binary search tree" + "one-based rank `k` when ordered from smallest to largest" | BST inorder traversal yields sorted order directly—just count the first `k` visited nodes |
| `1 <= k <= n <= 10^4`, valid `k` guaranteed | `O(h + k)` iterative inorder with early exit avoids touching the rest of the tree when `k` is small |
| Follow-up: frequent insertions/deletions and rank queries | Points to augmenting each BST node with `subtree_size` (an Order-Statistic Tree) for `O(h)` queries and updates |

**What this rules out:**
- **Collect-and-sort (`O(n log n)`):** Ignores the BST ordering invariant completely.
- **Max-heap of size `k` (`O(n log k)`):** Standard for *unsorted* arrays or general binary trees, but unnecessary here because the BST is already ordered.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Run a full recursive inorder traversal that appends every node value into a list `values`, then return `values[k - 1]`.
- **Counterexample / Bottleneck:** Suppose you have a balanced BST with `n = 10,000` nodes (`h ≈ 14`) and `k = 1` (find the minimum).
  - Building the full list visits all `10,000` nodes (`O(n)` time) and allocates an array of `10,000` integers (`O(n)` space).
  - Iterative inorder with early exit pushes just ~14 nodes down the left spine, pops once, sees `k == 0`, and returns immediately in `O(h + k) ≈ 15` steps and `O(h)` memory—leaving 99.8% of the tree untouched.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** You don't need the whole sorted sequence—only the first `k` elements of it. Simulating inorder traversal with an explicit stack lets you stop on the exact pop where `k` reaches `0`.
- **State / Invariant:**
  - `stack` holds ancestor nodes whose left subtrees have already been visited (or are currently being descended) and which have not yet been popped.
  - `k` tracks how many more inorder pops are needed to reach the target rank.
  - Every time a node is popped from `stack`, it is guaranteed to be the **next smallest unvisited node** in the BST.
- **Transition / Progression:**
  1. While `current is not None`, push `current` onto `stack` and move `current = current.left` (reach the smallest node in the current subtree).
  2. Pop `current = stack.pop()` — this is the next node in sorted order.
  3. Decrement `k`. If `k == 0`, return `current.val` immediately.
  4. Otherwise, move `current = current.right` so the next iteration visits the right subtree before backtracking to earlier ancestors on `stack`.

---

## 6. Visual Dry Run
Trace on **Example 2**: `root = [5, 3, 6, 2, 4, null, null, 1]`, `k = 3` → expected output `3`.

```text
          5
         / \
        3   6
       / \
      2   4
     /
    1
```

```text
Iter | Left Descent Pushed | Stack Before Pop (bot→top) | Popped | k After | Next current | Notes
-----+---------------------+----------------------------+--------+---------+--------------+---------------------------
  1  | 5, 3, 2, 1          | [5, 3, 2, 1]               |   1    |    2    | 1.right=None | 1st smallest = 1
  2  | (none)              | [5, 3, 2]                  |   2    |    1    | 2.right=None | 2nd smallest = 2
  3  | (none)              | [5, 3]                     |   3    |    0    | —            | k == 0 → return 3 early!
```

*Key decision at Iteration 3:* As soon as `3` is popped and `k` hits `0`, the loop returns `3` immediately—nodes `4` and `6` are never even visited!

---

## 7. Implementation Blueprint
1. **Initialize:** Create an empty `stack` and set `current = root`.
2. **Main loop:** Continue while `current is not None or stack` is non-empty:
   - Inner descent loop: while `current is not None`, push `current` onto `stack` and advance `current = current.left`.
3. **Update / Transition:**
   - Pop `current = stack.pop()`.
   - Decrement `k -= 1`; if `k == 0`, return `current.val`.
   - Advance `current = current.right`.
4. **Finalize:** Since `1 <= k <= n` is guaranteed, the loop always returns inside step 3. *(Bonus: Morris inorder traversal achieves `O(1)` auxiliary space via temporary predecessor threads, but must finish restoring every thread before returning—so it takes `O(n)` time instead of exiting early. For the follow-up with frequent mutations and rank queries, store `subtree_size` on each node and binary-search by `left.size` in `O(h)` time.)*

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - **`k = 1` (minimum element):** Descends the left spine once and returns the very first pop.
  - **`k = n` (maximum element):** Traverses the entire tree and returns the last pop (`O(n)` time).
  - **Single-node BST (`[0]`, `k = 1`):** Pushes `0`, pops `0`, `k` becomes `0`, returns `0`. Note `0` is a valid node value.
  - **Skewed BST:** Height `h = n`, so stack space reaches `O(n)`.
- **Implementation traps:**
  - **Off-by-one on 1-based `k`:** Decrementing `k` *after* checking `k == 0` returns the `(k + 1)`-th element instead of the `k`-th. Always decrement `k` upon popping, then check `k == 0`.
  - **Wrong `while` condition (`while stack:` alone):** Fails at the start when `stack` is empty and `current = root`, or after popping the root when `stack` is temporarily empty but `current = root.right` is still non-null! Always loop `while current is not None or stack:`.
  - **Returning early inside Morris traversal:** Leaves temporary `predecessor.right = current` threads intact, corrupting the BST into a cyclic graph.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `173. Binary Search Tree Iterator` | Not in repo | Uses the exact same explicit-stack inorder mechanism, exposing each pop lazily via `next()` and `hasNext()`. |
| `98. Validate Binary Search Tree` | `run 98` | Relies on the same BST inorder-is-sorted invariant, checking strict increase across all nodes rather than stopping at rank `k`. |
| `99. Recover Binary Search Tree` | Not in repo | Scans a BST in inorder (stack or Morris) to locate and swap two misplaced nodes. |
| `215. Kth Largest Element in an Array` | `run 215` | Contrasts `k`-th order-statistic queries on an *unsorted* array (min-heap or quickselect) with a BST where structure already provides sorted order. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is the outer loop condition `while current is not None or stack:` instead of just `while stack:`?
2. What is the exact time complexity of iterative inorder with early exit in terms of tree height `h` and `k`, and why does it beat flattening the tree into an array?
3. How would you augment the BST to answer the follow-up (frequent insertions, deletions, and `k`-th smallest queries) in `O(h)` time per operation?

</details>
