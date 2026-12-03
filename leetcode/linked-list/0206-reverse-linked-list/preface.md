# Preface: 206. Reverse Linked List

> **Topic:** `linked-list` · **Difficulty:** Easy · **Core Pattern:** Iterative Pointer Reversal

---

## 1. Prerequisites & Core Concepts
### Singly Linked List & In-Place Pointer Reversal
- **What it is:** A linear chain of nodes where each `ListNode` holds a value (`val`) and a single forward reference (`next`) to the following node (or `None` at the tail). Unlike an array, you cannot index backward or jump to arbitrary positions—navigation is strictly one-directional.
- **How it works:** Reversing a singly linked list in place means redirecting every `node.next` arrow to point to its predecessor instead of its successor. Because overwriting `current.next` severs the only link to the rest of the list, you must always save `current.next` in a temporary reference before flipping the pointer.
- **Key operations & costs:**

| Operation | Time | Space | Notes |
| --- | --- | --- | --- |
| Read / rebind `node.next` | `O(1)` | `O(1)` | Direct object reference assignment |
| Full list traversal | `O(n)` | `O(1)` | Follow `next` pointers until `None` |
| Iterative in-place reversal | `O(n)` | `O(1)` | 3 pointers (`previous`, `current`, `following`) |
| Recursive reversal | `O(n)` | `O(n)` | Call stack grows to depth `n` |

- **Python toolkit:**
  No standard-library imports are needed—this problem uses only Python's built-in object references, `None` identity checks (`is None` / `is not None`), and simple local variables. Note that Python evaluates right-hand expressions before binding targets, though writing explicit sequential assignments with a named `following` variable keeps pointer updates clear and bug-free.

---

## 2. Problem Reframing
- **In plain English:** Flip the direction of every `next` link in a singly linked list using the existing node objects, turning the original tail into the new head and the original head into the new tail.
- **Input → Output:** Given `head: ListNode | None` (possibly `None` for an empty list), return the `ListNode` that is now the head of the reversed list, or `None` if the input list is empty.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "reverse the order of its nodes" & "reuse the original nodes" | You must rewire existing `next` pointers in place rather than allocating new `ListNode` instances. |
| `0 <= number of nodes <= 5,000` | `O(n)` time is trivially fast; note that `5,000` exceeds Python's default recursion limit (`1,000`), which strongly favors the `O(1)`-space iterative approach in practice. |
| Singly linked list (only `.next`, no `.prev`) | You cannot walk backward from the tail; you must build the reversed prefix incrementally from the front while preserving a handle to the unprocessed suffix. |
| Follow-up asks for both iterative and recursive versions | Iterative pointer reversal achieves optimal `O(1)` auxiliary space; recursion is a clean conceptual counterpart that trades `O(n)` call-stack space for post-order rewiring. |

**What this rules out:**
- **Two-pointer value swapping (left/right inward):** Works on arrays or doubly linked lists, not singly linked lists without extra storage, and would mutate values instead of reversing node links.
- **Collecting nodes into a Python `list` and relinking:** Valid brute force (`O(n)` time), but wastes `O(n)` auxiliary space when 3 pointers suffice.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either (a) flip `current.next = previous` before saving `current.next`, or (b) collect every node into an auxiliary array and relink backward, or (c) create brand-new nodes with reversed values.
- **Counterexample / Bottleneck:**
  - **Forgetting to save `following`:** On `1 -> 2 -> 3 -> None`, setting `1.next = None` immediately drops the only reference to `2 -> 3 -> None`. The loop terminates after one node and returns `[1]` instead of `[3, 2, 1]`.
  - **Self-cycle in recursive or careless rewiring:** If you forget to clear the original head's forward link (`head.next = None` in recursion, or initializing `previous = head` instead of `None`), on `[1, 2]` node `1` points to `2` and `2` points back to `1`, creating an infinite cycle `2 <-> 1`!
  - **Allocating new nodes:** Explicitly violates the problem requirement to reuse the original node objects.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Think of the list as two separate lists side by side: a **reversed prefix** (initially empty, headed by `previous = None`) and an **unprocessed suffix** (initially the whole list, headed by `current = head`). Each iteration peels the front node off the suffix and pushes it onto the front of the reversed prefix.
- **State / Invariant:** At the start of every loop iteration:
  1. `previous` points to the valid head of the completely reversed prefix (terminating in `None`).
  2. `current` points to the head of the remaining untouched suffix.
  3. Every node in the original list belongs to exactly one of the two chains, with no cycles.
- **Transition / Progression:** Save `following = current.next` so the suffix stays reachable. Rebind `current.next = previous` to detach `current` from the suffix and prepend it to the reversed prefix. Advance both boundaries one step forward: `previous = current`, then `current = following`. Because `current` moves strictly forward along a finite acyclic list, the loop terminates in exactly `n` steps when `current is None`, at which point `previous` is the head of the fully reversed list.

---

## 6. Visual Dry Run
Tracing Example 1: `head = [1, 2, 3, 4, 5]`

```text
Init:   previous = None
        current  = 1 -> 2 -> 3 -> 4 -> 5 -> None

Step 1: save following = 2
        flip 1.next -> None
        advance previous = 1, current = 2
        Reversed:  1 -> None
        Remaining: 2 -> 3 -> 4 -> 5 -> None

Step 2: save following = 3
        flip 2.next -> 1
        advance previous = 2, current = 3
        Reversed:  2 -> 1 -> None
        Remaining: 3 -> 4 -> 5 -> None

Step 3: save following = 4
        flip 3.next -> 2
        advance previous = 3, current = 4
        Reversed:  3 -> 2 -> 1 -> None
        Remaining: 4 -> 5 -> None

Step 4: save following = 5
        flip 4.next -> 3
        advance previous = 4, current = 5
        Reversed:  4 -> 3 -> 2 -> 1 -> None
        Remaining: 5 -> None

Step 5: save following = None
        flip 5.next -> 4
        advance previous = 5, current = None
        Reversed:  5 -> 4 -> 3 -> 2 -> 1 -> None
        Remaining: None

Stop (current is None) -> return previous (node 5).
```

Key decision at every step: saving `following` *before* mutating `current.next` is the only thing keeping the remaining chain alive.

---

## 7. Implementation Blueprint
1. **Initialize:** Set `previous = None` (empty reversed prefix) and `current = head` (start of unprocessed list).
2. **Main loop:** Continue while `current is not None`.
3. **Update / Transition:**
   - Capture the next node in `following = current.next`.
   - Reverse the current link by pointing `current.next` to `previous`.
   - Shift the boundary forward: assign `previous = current`, then `current = following`.
4. **Finalize:** Once `current` reaches `None`, return `previous` (which is naturally `None` if the input was empty, or the original tail otherwise).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - **Empty list (`head = None`):** The `while` loop never executes and `previous` (`None`) is returned immediately—no special-case `if` needed.
  - **Single node (`[1]`):** One iteration sets `1.next = None`, `previous = 1`, `current = None`, returning `1`.
  - **Two nodes (`[1, 2]`):** Minimal non-trivial case that exposes cycle bugs if the original head's `next` isn't set to `None`.
- **Implementation traps:**
  - **Mutating before saving:** Updating `current.next = previous` before storing `current.next` loses the rest of the list.
  - **Returning `current` instead of `previous`:** When the loop exits, `current` is guaranteed to be `None`; the new head is always `previous`.
  - **Recursion depth limit in Python:** For `n = 5,000`, a naive recursive solution hits Python's default recursion limit (`~1,000`) unless `sys.setrecursionlimit` is raised—another strong reason to default to the iterative solution.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `92. Reverse Linked List II` | Not in repo | Reverses only a sub-segment `[left, right]` and stitches the reversed sub-list back between its boundary neighbors. |
| `25. Reverse Nodes in k-Group` | `run 25` | Applies this exact reversal subroutine repeatedly to consecutive chunks of size `k`, wiring each group's new head and tail together. |
| `143. Reorder List` | `run 143` | Uses in-place reversal on the second half of the list before interleaving the two halves. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. What exact invariant do `previous` and `current` maintain at the start of every iteration of the iterative loop?
2. Why does reversing a singly linked list require a third temporary pointer (`following`), and what fails if you skip it?
3. If you write the recursive version, why is `head.next = None` mandatory after `head.next.next = head`, and what breaks on `[1, 2]` if you omit it?

</details>
