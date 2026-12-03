# Preface: 19. Remove Nth Node From End of List

> **Topic:** `linked-list` · **Difficulty:** Medium · **Core Pattern:** Two Pointers (Fixed Gap) with Sentinel Node

---

## 1. Prerequisites & Core Concepts

### Singly Linked List Deletion & Predecessor Access
- **What it is:** A singly linked list only stores forward links (`node.next`), never backward links. To delete a target node `T`, you must hold a reference to `T`'s **predecessor** `P` so you can rewire `P.next = P.next.next`.
- **How it works:** If you land a pointer directly on `T`, you cannot step backward to update `P.next`. Therefore, deletion algorithms always stop *one node before* the target.
- **Key operations & costs:**
  - Advance a pointer one step (`curr = curr.next`): `O(1)`
  - Unlink `P.next` given predecessor `P` (`P.next = P.next.next`): `O(1)`
  - Locate the `n`-th node from the end: `O(L)` time, `O(1)` space

### Sentinel (Dummy) Node & Fixed-Gap Two Pointers
- **What it is:** A dummy node (`sentinel`) linked right before `head` (`sentinel.next = head`), paired with two pointers (`ahead` and `behind`) that walk forward separated by a constant distance `n`.
- **How it works:**
  - The **sentinel** guarantees that even the original `head` has a valid predecessor (`sentinel`), removing every special case for deleting the first node.
  - The **fixed gap** turns "count from the end" into "detect the end": once `ahead` leads `behind` by `n` steps and both move in lockstep, the moment `ahead` reaches the tail (`ahead.next is None`), `behind` is guaranteed to sit `n` steps before the tail—which is the exact predecessor of the `n`-th node from the end.
- **Python toolkit:**
  - No standard-library imports are needed; Python built-ins (`range`, `None`, `ListNode`) suffice.
  - Initialize the sentinel cleanly with `sentinel = ListNode(next=head)` (or `ListNode(0, head)`).
  - Use `for _ in range(n):` to establish the `n`-step head start, and loop `while ahead.next is not None:` so `ahead` stops *on* the tail rather than stepping off into `None`.

---

## 2. Problem Reframing
- **In plain English:** Given a singly linked list and an integer `n` (`1`-indexed from the tail), delete the `n`-th node from the back and return the head of the updated list—ideally in a single forward traversal.
- **Input → Output:** Head pointer `head` of a non-empty linked list (`1 <= sz <= 30`) and `1 <= n <= sz` → head of the modified list (or `None` if the only node was removed).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "node that is `n` positions from the end" | Distance is measured relative to the tail, which isn't known up front—a fixed-gap two-pointer offset measures from the tail without computing length first. |
| "Follow-up: Can you do this in one pass?" | Explicitly rules out the naive two-pass "count length, then walk `L - n` steps" approach. |
| `1 <= n <= sz` (and `1 <= sz <= 30`) | `n` is guaranteed valid, and `n == sz` *can* happen (meaning the head itself gets deleted)—use a sentinel node so head deletion needs no special branch. |
| Singly linked list (no `.prev` pointer) | You must stop `behind` at the **predecessor** of the deleted node, not on the node itself. |

**What this rules out:**
- **Fast/slow (2x speed) pointers:** A 2x-speed runner finds the *middle* (`L // 2`) or detects cycles, not an arbitrary offset `n` from the tail. Here both pointers move at 1x speed once the `n`-node head start is established.
- **Storing all nodes in an array/stack:** Works in one pass, but costs `O(L)` extra memory when `O(1)` is achievable with two pointers.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:**
  1. Walk the whole list once to compute its length `L`, then walk `L - n` steps from a sentinel in a second pass to unlink the target.
  2. Or try one pass *without* a sentinel node by starting `ahead = behind = head`.
- **Counterexample / Bottleneck:**
  - **Two-pass approach:** Still `O(L)` time, but visits up to `2L - n` nodes and fails the single-pass follow-up constraint.
  - **Missing sentinel (`ahead = behind = head`):** On `head = [1], n = 1` (Example 2) or `head = [1, 2], n = 2`, advancing `ahead` by `n` steps pushes `ahead` to `None`. Then checking `while ahead.next is not None` crashes with `AttributeError: 'NoneType' object has no attribute 'next'`.
  - **Off-by-one stop condition:** Starting both at `sentinel`, advancing `ahead` by `n` steps, and looping `while ahead is not None:` instead of `while ahead.next is not None:` lands `behind` *directly on* the target node rather than its predecessor—making deletion impossible.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Imagine holding a rigid ruler of length `n` and sliding it rightward down the list until its right tip touches the very last node. Its left tip automatically rests right before the `n`-th node from the end—no length calculation required.
- **State / Invariant:**
  - Index the sentinel as position `0` and the real list nodes as positions `1, 2, ..., L`.
  - After the initial `for` loop, `ahead` is at position `n` and `behind` is at position `0`, so the gap `pos(ahead) - pos(behind) == n` holds.
  - Every iteration of the `while` loop increments both positions by `1`, preserving `pos(ahead) - pos(behind) == n`.
- **Transition / Progression:** When `ahead.next is None`, `ahead` is at position `L` (the tail). By the invariant, `behind` is at position `L - n`. Since the `n`-th node from the end is at position `L - n + 1`, `behind.next` is *always* the exact node to delete—even when `n == L` (`behind` stays at position `0`, the sentinel, so `sentinel.next` gets bypassed).

---

## 6. Visual Dry Run
Trace on **Example 1**: `head = [1, 2, 3, 4, 5]`, `n = 2`. Expected: `[1, 2, 3, 5]`.

```text
Positions:  0     1     2     3     4     5
List:       S -> [1] -> [2] -> [3] -> [4] -> [5] -> None

Phase 1: Create n = 2 gap (advance `ahead` 2 steps from S)
  Start:    ahead = S (0),  behind = S (0)
  Step 1:   ahead = 1 (1),  behind = S (0)
  Step 2:   ahead = 2 (2),  behind = S (0)    <-- gap is now 2 - 0 = 2

Phase 2: Slide both together while ahead.next is not None
  Iter 1:   ahead = 3 (3),  behind = 1 (1)    (ahead.next is 4)
  Iter 2:   ahead = 4 (4),  behind = 2 (2)    (ahead.next is 5)
  Iter 3:   ahead = 5 (5),  behind = 3 (3)    (ahead.next is None -> STOP!)

Phase 3: Unlink behind.next
  behind is [3], behind.next is [4] (2nd from end)
  [3].next = [4].next  ==>  [3] -> [5]

Return sentinel.next:  [1] -> [2] -> [3] -> [5]
```

Check the head-deletion edge case (`head = [1], n = 1`):
- Phase 1 moves `ahead` 1 step from `S` to `[1]`.
- `ahead.next` is already `None`, so Phase 2 executes 0 times (`behind` stays at `S`).
- Phase 3 sets `S.next = [1].next = None` and returns `None` (`[]`).

---

## 7. Implementation Blueprint
1. **Initialize:** Create `sentinel` pointing to `head`, and place both `ahead` and `behind` at `sentinel`.
2. **Build the gap:** Advance `ahead` forward `n` times so it leads `behind` by `n` nodes.
3. **Slide in lockstep:** While `ahead.next` is not `None`, advance both `ahead` and `behind` by one node.
4. **Unlink target:** Reassign `behind.next` to `behind.next.next`, bypassing the `n`-th node from the end.
5. **Finalize:** Return `sentinel.next` as the updated head.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single-node list (`head = [1], n = 1`): Removing the only node must return `None`.
  - Removing the head of a multi-node list (`head = [1, 2], n = 2`): `behind` never moves off `sentinel`; `sentinel.next` updates to node `2`.
  - Removing the tail (`head = [1, 2], n = 1`): `behind` stops at node `1`, `behind.next.next` is `None`, cleanly truncating the tail.
- **Implementation traps:**
  - **Returning `head` instead of `sentinel.next`:** Silently returns the *deleted* head whenever `n == sz`.
  - **Stopping when `ahead is None` instead of `ahead.next is None`:** Overshoots by 1 node (if gap was `n`, `behind` lands on the target itself instead of its predecessor). Either advance `ahead` by `n` and stop at `ahead.next is None`, OR advance `ahead` by `n + 1` and stop at `ahead is None`—never mix the two conventions!
  - **Starting `ahead` and `behind` at `head` without a sentinel:** Breaks when `n == sz` because there is no predecessor node before `head`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `61. Rotate List` | Not in repo | Also locates a cut point `k` nodes from the end of a singly linked list, though `k` can exceed list length so computing `L` first (for `k % L`) is unavoidable. |
| `143. Reorder List` | `run 143` | Uses two pointers at different speeds (1x / 2x) to locate a relative position (the midpoint) in one pass rather than a fixed `n`-node gap. |
| `82. Remove Duplicates from Sorted List II` | Not in repo | Uses the exact same sentinel-plus-predecessor deletion idiom so removing nodes at the head requires zero special-case logic. |
| `141. Linked List Cycle` | `run 141` | Contrasts fixed-gap two pointers with variable-speed (Floyd's tortoise-and-hare) two pointers on singly linked lists. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. If `ahead` and `behind` both start at `sentinel` and `ahead` advances `n` steps, should the lockstep loop check `ahead is not None` or `ahead.next is not None`? Why?
2. Trace mentally what happens when `head = [1, 2]` and `n = 2` (deleting the head). Where do `ahead` and `behind` end up, and why must you return `sentinel.next` instead of `head`?
3. Why does the fixed-gap approach guarantee `O(L)` time and `O(1)` space in strictly one pass?

</details>
