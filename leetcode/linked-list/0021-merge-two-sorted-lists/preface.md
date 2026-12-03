# Preface: 21. Merge Two Sorted Lists

> **Topic:** `linked-list` · **Difficulty:** Easy · **Core Pattern:** Iterative Two-Pointer Splice with Sentinel Node

---

## 1. Prerequisites & Core Concepts

### Sorted Two-Pointer Merge (Splicing Linked Lists)
- **What it is:** Combining two already-sorted sequences into one sorted sequence by repeatedly comparing only their current front elements and advancing whichever front was smaller.
- **How it works:** Because both inputs are nondecreasing, the smallest unmerged element across *all* remaining nodes is guaranteed to be either `list1` or `list2`—you never need to look past the two current heads. For linked lists, instead of allocating new nodes, you **splice** existing `ListNode` objects directly by rewiring `.next` pointers in place.
- **Key operations & costs:**
  - Compare front values (`list1.val <= list2.val`): `O(1)`
  - Splice chosen node onto merged tail (`end.next = chosen; end = chosen`): `O(1)`
  - Attach entire remaining sorted tail once one list finishes (`end.next = remainder`): `O(1)` (no need to loop through the remaining nodes!)
- **Python toolkit:**
  - No standard-library imports are needed; Python built-ins (`ListNode`, `None`, conditional expression) handle everything.
  - A dummy node `sentinel = ListNode()` with a moving `end = sentinel` pointer avoids special-casing which list supplies the merged head.
  - At the end of the loop, `end.next = list1 if list1 is not None else list2` (or `list1 or list2`) attaches whichever list still has nodes in a single `O(1)` pointer assignment.

---

## 2. Problem Reframing
- **In plain English:** Given two sorted singly linked lists, weave their existing nodes together into a single sorted linked list while preserving all duplicate values.
- **Input → Output:** Two sorted list heads `list1` and `list2` (either or both may be `None`) → head of the merged nondecreasing list containing every node from both inputs (`None` if both are empty).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "two nondecreasing singly linked lists" | Inputs are already sorted—exploiting this drops time from `O((m + n) log(m + n))` down to linear `O(m + n)`. |
| "splice their existing nodes" | Rewire `.next` pointers in place (`O(1)` extra space) rather than allocating fresh `ListNode` copies. |
| "Each of the two lists has between 0 and 50 nodes" | Either or both lists can be empty (`[]`), so handle `None` inputs gracefully without assuming non-empty heads. |
| "Keep every node, including nodes with equal values" | Never deduplicate; using `<=` breaks ties deterministically by taking from `list1` first (keeping the merge stable). |

**What this rules out:**
- **Collect-and-sort (`values.sort()`):** Ignores that the inputs are already sorted (`O((m + n) log(m + n))` instead of `O(m + n)`), uses `O(m + n)` memory, and allocates new nodes instead of splicing existing ones.
- **Recursion (as the space-optimal choice):** Clean in code, but consumes `O(m + n)` call-stack space (and could hit Python's recursion limit on longer lists), whereas the iterative sentinel approach uses `O(1)` space.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Dump all node values into a Python list, call `.sort()`, and construct a brand-new linked list—or write a loop that checks `if head is None` on every iteration to initialize the merged head.
- **Counterexample / Bottleneck:**
  - **Sort-all approach:** Does `O((m + n) log(m + n))` work and `O(m + n)` space even when both lists are already sorted, and creates new `ListNode` instances instead of splicing the existing ones.
  - **Looping through the leftover tail:** Writing `while list1: ...` and `while list2: ...` after the main loop works, *but* needlessly traverses the entire leftover chain when a single `end.next = list1 or list2` links all remaining nodes in `O(1)` time.
  - **Forgetting `end = end.next`:** On `list1 = [1, 2]`, `list2 = [3]`, overwriting `end.next` without advancing `end` drops earlier nodes and produces `[2, 3]` instead of `[1, 2, 3]`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Think of two sorted decks of cards laid face-up on a table. At every turn, the globally smallest remaining card *must* be on top of one of the two piles—take it, place it at the end of your merged row, and once one pile runs out, slide the entire remaining pile onto the end in one move.
- **State / Invariant:** At the start of every iteration of the `while` loop:
  - `sentinel.next .. end` is a valid, sorted chain containing all nodes consumed so far.
  - Every value in `sentinel.next .. end` is `<=` both `list1.val` and `list2.val` (when non-`None`).
  - `list1` and `list2` remain intact sorted chains of all unmerged nodes.
- **Transition / Progression:** Compare `list1.val` and `list2.val`. Attach the smaller node to `end.next`, advance that list's pointer by one, and advance `end` to the newly attached node. Strictly one node moves from the inputs to the merged chain per step, so the loop finishes in at most `m + n` steps—often fewer if one list empties early.

---

## 6. Visual Dry Run
Trace on **Example 1**: `list1 = [1a, 2, 4a]`, `list2 = [1b, 3, 4b]`. Expected: `[1, 1, 2, 3, 4, 4]`.

```text
Init: sentinel -> None, end = sentinel

Step | list1        | list2        | Compare   | Pick | Merged chain (sentinel.next)
-----+--------------+--------------+-----------+------+------------------------------
  1  | 1a -> 2 -> 4a| 1b -> 3 -> 4b| 1 <= 1    | 1a   | 1a
  2  | 2 -> 4a      | 1b -> 3 -> 4b| 2 > 1     | 1b   | 1a -> 1b
  3  | 2 -> 4a      | 3 -> 4b      | 2 <= 3    | 2    | 1a -> 1b -> 2
  4  | 4a           | 3 -> 4b      | 4 > 3     | 3    | 1a -> 1b -> 2 -> 3
  5  | 4a           | 4b           | 4 <= 4    | 4a   | 1a -> 1b -> 2 -> 3 -> 4a
  6  | None         | 4b           | loop ends | --   | attach remainder `4b` in O(1)

Final: 1a -> 1b -> 2 -> 3 -> 4a -> 4b -> None
```

Key decision at **Step 6**: Because `list1` hit `None`, the loop stops immediately and splices the entire rest of `list2` (`4b -> None`) onto `end.next` in one `O(1)` operation—even if `list2` still had 40 nodes left.

---

## 7. Implementation Blueprint
1. **Initialize:** Create a dummy `sentinel` node and set `end = sentinel`.
2. **Main loop:** While both `list1` and `list2` are not `None`:
   - Compare `list1.val` and `list2.val`.
   - Select the node with the smaller value (using `<=` on `list1` for stability), and advance that list's head pointer to its `.next`.
   - Link `end.next` to the chosen node and move `end` forward to that node.
3. **Attach remainder:** Once the loop ends, at most one list is still non-`None`. Point `end.next` directly to whichever of `list1` or `list2` is not `None` (or `None` if both are empty).
4. **Finalize:** Return `sentinel.next`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Both lists empty (`[], []`): Loop runs 0 times, `end.next = None`, returns `None`.
  - One list empty (`[], [0]`): Loop runs 0 times, `end.next` points directly to `[0]`, returns `[0]`.
  - All elements of `list1` strictly smaller than `list2` (`[1, 2], [5, 6]`): Consumes all of `list1`, then splices `[5, 6]` in `O(1)`.
  - Negative values and duplicates (`[-100, -100], [-100, 0]`): Never assume node values are positive or unique; never initialize sentinel logic based on node values.
- **Implementation traps:**
  - **Mutating `chosen.next` before saving `list1.next`:** Always advance `list1 = list1.next` (or `list2 = list2.next`) cleanly; don't overwrite the chosen node's `.next` before stepping past it.
  - **Forgetting to splice the remainder after the loop:** Drops the tail of the longer (or larger-valued) list.
  - **Returning `sentinel` instead of `sentinel.next`:** Prepends a stray `0` node to the merged output.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `23. Merge k Sorted Lists` | `run 23` | Generalizes merging 2 sorted lists to `k` sorted lists, using `merge_two` as the core subroutine inside divide-and-conquer pairwise merging. |
| `148. Sort List` | Not in repo | Uses this exact `O(1)`-space two-pointer linked-list merge as the merge phase of merge sort on an unsorted linked list. |
| `86. Partition List` | Not in repo | Uses the same sentinel + tail-splicing pattern, but splits one list into two sentinel chains (`< x` and `>= x`) before concatenating them. |
| `2. Add Two Numbers` | `run 2` | Also advances two linked-list pointers in lockstep behind a sentinel node, but allocates summed digit nodes with a carry instead of splicing existing nodes. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why can you finish the merge in `O(1)` once either `list1` or `list2` becomes `None`, instead of looping through the remaining nodes?
2. How does the iterative approach compare to the recursive approach in time and space complexity?
3. Why does choosing `list1` when `list1.val <= list2.val` preserve relative order, and what happens if both input lists are empty?

</details>
