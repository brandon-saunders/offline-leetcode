# Preface: 141. Linked List Cycle

> **Topic:** `linked-list` · **Difficulty:** Easy · **Core Pattern:** Floyd's Cycle Detection (Fast & Slow Pointers)

---

## 1. Prerequisites & Core Concepts
### Fast and Slow Pointers (Floyd's Tortoise and Hare)
- **What it is:** A two-pointer traversal pattern on a linked structure where one pointer (`slow`) advances 1 node per step and a second pointer (`fast`) advances 2 nodes per step.
- **How it works:** Because every node in a singly linked list has at most one outgoing `next` pointer, following `next` traces a deterministic functional path that either terminates at `None` or enters a single cycle forever. On a finite acyclic chain, the faster pointer reaches `None` first; inside a cycle, the relative speed difference of 1 node per step guarantees `fast` catches and lands on `slow` rather than jumping over it.
- **Key operations & costs:**
  - Advance `slow` by 1 (`slow = slow.next`): `O(1)`
  - Advance `fast` by 2 (`fast = fast.next.next`): `O(1)`
  - Identity check (`slow is fast`): `O(1)`
  - Total traversal: `O(n)` time, `O(1)` auxiliary space
- **Python toolkit:** This problem uses only Python built-ins (no standard-library imports required).
  - Use identity comparison (`slow is fast`, `fast is not None`) rather than value equality (`==`). Distinct nodes can hold identical `.val` integers (e.g., `[1, 1]` with no cycle), so comparing values would produce false positives.
  - Guard two-step advances with `fast is not None and fast.next is not None` so `fast.next.next` never raises `AttributeError`.
  - For the `O(n)`-space baseline, a built-in `set()` can store `ListNode` references directly because user-defined class instances in Python hash by object identity by default.

---

## 2. Problem Reframing
- **In plain English:** Starting from `head`, follow `next` pointers repeatedly and determine whether you will eventually revisit an earlier node or hit `None`. You cannot see the test harness's `pos` parameter, and you should ideally avoid extra memory.
- **Input → Output:** Given `head: ListNode | None` (possibly empty), return `True` if any cycle is reachable from `head`, or `False` if the chain terminates at `None`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Can reach the same node again" by following `next` | Cycle detection in a directed graph where every node has out-degree ≤ 1. |
| `0 <= n <= 10^4` and **Follow-up:** `O(1)` auxiliary memory | `O(n)` time is required, and storing a `visited` hash set (`O(n)` space) misses the optimal space target. |
| Singly linked list (no `prev` pointers, no random access) | Any `O(1)`-space solution must rely solely on a constant number of forward-moving pointers. |

**What this rules out:**
- **Sorting or value hashing:** Node values are not unique (`-10^5 <= Node.val <= 10^5`), so tracking seen values instead of node identities fails on duplicate values.
- **DFS with color states / Union-Find:** General graph cycle detectors require `O(V)` state arrays; because each node has only one `next` pointer, there is no branching, so two pointers suffice.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Record every visited node reference in a `set()` as you walk from `head`, returning `True` on a repeat or `False` at `None`. (Or worse, mutate `node.val = None` as a "visited" marker.)
- **Counterexample / Bottleneck:**
  - The `visited` hash set works in `O(n)` time, but uses `O(n)` extra memory—storing up to `10^4` references—failing the `O(1)` auxiliary space follow-up.
  - A tempting "check values in a set" shortcut breaks immediately on `head = [1, 1], pos = -1`: node 0 (`val = 1`) and node 1 (`val = 1`) share a value yet form no cycle, falsely returning `True`.
  - Mutating node values destroys the caller's list and is unacceptable whenever the input is read-only.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Imagine two runners on a track—one running at 1 step/tick and the other at 2 steps/tick. If the track is a straight line, the faster runner simply hits the finish (`None`). If the track loops, once the slower runner enters the loop, the faster runner is already somewhere inside it and closes the clockwise distance to the slower runner by **exactly 1 node per tick**, making a collision unavoidable.
- **State / Invariant:**
  - Both `slow` and `fast` start at `head`.
  - After $t$ loop iterations, `slow` is at distance $t$ from `head` and `fast` is at distance $2t$ from `head`.
  - Why `fast` can never "skip over" `slow`: suppose `fast` were 1 step behind `slow` (gap = 1). On the next tick, `slow` moves +1 and `fast` moves +2, so `fast` lands directly on `slow` (gap = 0). If gap = 2, next tick gap = 1, then 0. Because the gap decreases by 1 each step, it hits 0 before wrapping around—taking at most $C$ iterations (where $C$ is the cycle length) after `slow` enters the cycle.
- **Transition / Progression:** Check the loop condition (`fast` and `fast.next` are not `None`), advance both pointers *before* comparing `slow is fast` (since they start equal at `head`), and terminate on either collision (`True`) or end-of-list (`False`).

---

## 6. Visual Dry Run
Tracing Example 1: `head = [3, 2, 0, -4], pos = 1` (`3 -> 2 -> 0 -> -4 -> 2 -> ...`)

```text
Cycle structure:  3 -> 2 -> 0 -> -4
                       ^          |
                       +----------+

Step | slow | fast | fast & fast.next valid? | Action & Check (slow is fast?)
-----+------+------+-------------------------+----------------------------------------
  0  |  3   |  3   | Yes (3, 2)              | Init at head (do NOT check before move)
  1  |  2   |  0   | Yes (0, -4)             | slow: 3->2, fast: 3->2->0  | 2 is 0? No
  2  |  0   |  2   | Yes (2, 0)              | slow: 2->0, fast: 0->-4->2 | 0 is 2? No
  3  | -4   | -4   | —                       | slow: 0->-4, fast: 2->0->-4| -4 is -4? YES!
                                               -> Return True
```

Notice the gap from `fast` behind `slow` inside the cycle `(2 -> 0 -> -4)`:
- At step 1 (`slow = 2, fast = 0`): `fast` needs 2 steps (`0 -> -4 -> 2`) to reach `slow` (gap = 2).
- At step 2 (`slow = 0, fast = 2`): `fast` needs 1 step (`2 -> 0`) to reach `slow` (gap = 1).
- At step 3 (`slow = -4, fast = -4`): gap = 0 → exact meeting.

---

## 7. Implementation Blueprint
1. **Initialize:** Set both `slow` and `fast` to `head`.
2. **Main loop:** Loop while `fast is not None` and `fast.next is not None`.
3. **Advance & check:**
   - Move `slow` forward by one node (`slow.next`).
   - Move `fast` forward by two nodes (`fast.next.next`).
   - Immediately test object identity: if `slow is fast`, return `True`.
4. **Finalize:** If the loop exits naturally, `fast` reached the end of an acyclic list—return `False`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Empty list (`head = None`): the `while` condition fails immediately and returns `False`.
  - Single node, no cycle (`[1], pos = -1`): `fast.next` is `None`, so the loop never executes and returns `False`.
  - Single-node self-loop (`[1], pos = 0`): `fast` and `fast.next` are both node `1`; after 1 iteration, `slow` and `fast` are both node `1`, so `slow is fast` returns `True`.
  - Two-node cycle (`[1, 2], pos = 0`): after 2 iterations both land on node `1` and return `True`.
- **Implementation traps:**
  - **Checking `slow is fast` before moving:** Because both start at `head`, checking at the top of the loop falsely returns `True` for every non-empty list.
  - **Missing `fast is not None` in the guard:** If `fast` lands on `None` after jumping two steps from the second-to-last node, evaluating `fast.next` without checking `fast is not None` first throws `AttributeError`.
  - **Using `slow == fast` or `slow.val == fast.val`:** Always use `is` to verify pointer identity, not value equality.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `142. Linked List Cycle II` | Not in repo | Extends this exact algorithm with a second pointer phase to return the *entrance node* of the cycle rather than just a boolean. |
| `287. Find the Duplicate Number` | `run 287` | Applies Floyd's cycle detection to an implicit linked list formed by array indices `i -> nums[i]` without modifying the array. |
| `202. Happy Number` | `run 202` | Uses the same slow/fast pointer collision principle on an implicit sequence of digit-square sums instead of explicit `ListNode` objects. |
| `143. Reorder List` | `run 143` | Uses the same 1x/2x slow-fast pointer mechanic, but on an acyclic list to locate the midpoint rather than detect a loop. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why can the `fast` pointer (moving 2 steps) never jump *over* the `slow` pointer (moving 1 step) inside a cycle?
2. Why must you check `slow is fast` *after* advancing the pointers rather than at the top of the `while` loop, and why `is` instead of `==`?
3. What happens on a 1-node self-loop (`1 -> 1`) vs. a 1-node acyclic list (`1 -> None`) under the condition `while fast is not None and fast.next is not None`?

</details>
