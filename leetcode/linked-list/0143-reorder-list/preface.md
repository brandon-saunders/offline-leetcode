# Preface: 143. Reorder List

> **Topic:** `linked-list` · **Difficulty:** Medium · **Core Pattern:** Middle Split + In-Place Reversal + Alternating Merge

---

## 1. Prerequisites & Core Concepts
### Composing Three Fundamental Linked-List Primitives
- **What it is:** Rather than inventing a single complex pointer dance, many linked-list rearrangements decompose cleanly into three standard `O(n)`-time, `O(1)`-space building blocks:
  1. **Middle split** using fast/slow pointers to bisect the list into a front half and a back half.
  2. **Iterative in-place reversal** using three pointers (`reversed_head`, `current`, `following`) to flip the second half's `next` links.
  3. **Alternating zip/merge** to interleave nodes one-by-one from the front half and the reversed back half.
- **How it works:** Singly linked lists can only walk forward, so accessing `Ln, L(n-1), ...` directly is impossible without `O(n)` extra storage. Reversing the second half transforms "walk backward from the tail" into a normal forward scan, letting you zip both halves together in a single linear pass.
- **Key operations & costs:**
  - Find middle with slow/fast pointers: `O(n)` time, `O(1)` space
  - Detach & reverse second half: `O(n)` time, `O(1)` space
  - Interleave two halves: `O(n)` time, `O(1)` space
  - Total: `O(n)` time (three clean linear passes), `O(1)` auxiliary space
- **Python toolkit:** This problem uses only Python built-ins (no standard-library imports required).
  - Always save `next_first = first.next` and `next_second = second.next` **before** reassigning `first.next` and `second.next`; overwriting `.next` prematurely drops the rest of the list.
  - Mutate node links in place and return `None` (an implicit return or bare `return` for base cases of length ≤ 1).

---

## 2. Problem Reframing
- **In plain English:** Fold a singly linked list in half by interleaving its first half (going forward) with its second half (going backward): first node, last node, second node, second-to-last node, and so on—strictly by rewiring `.next` pointers in place.
- **Input → Output:** Given `head: ListNode | None` (`1 <= n <= 5 * 10^4`), mutate the links in place so `head` leads the sequence `L0 -> Ln -> L1 -> L(n-1) -> ...`, and return `None`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Alternating nodes from its front and back" (`L0 -> Ln -> L1 -> L(n-1)`) | Needs simultaneous traversal from the front forward and the back backward—classic cue to reverse the second half. |
| "Change links between existing nodes; do not change their values" | Must rewire `.next` pointers rather than copying/swapping `.val` fields. |
| `1 <= n <= 5 * 10^4` | Rules out `O(n^2)` repeated tail-finding; requires `O(n)` time (and `O(1)` space optimally). |

**What this rules out:**
- **Repeatedly walking to the tail to pull the last node:** Scanning to the end for each of the `n / 2` insertions takes `O(n^2)` time, which will TLE at `5 * 10^4` nodes (~`1.25 * 10^9` steps).
- **Collecting nodes in a `list` / `deque`:** Gives `O(n)` time and is a good brute-force baseline, but uses `O(n)` extra memory instead of `O(1)`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either (a) store all nodes in an array and weave with `left`/`right` indices (`O(n)` space), or (b) repeatedly walk to the end of the list to grab the tail node (`O(n^2)` time), or (c) split and reverse **without** detaching the first half (`slow.next = None`).
- **Counterexample / Bottleneck:**
  - On `head = [1, 2, 3, 4]`, if you reverse starting at `3` (`4 -> 3 -> None`) but forget to set `2.next = None`, then `2` still points to `3`. After weaving `1 -> 4 -> 2 -> 3`, look at `next_first` on the second iteration: `2.next` was `3`, so `3.next` gets wired back to `3`—creating a **self-cycle** (`1 -> 4 -> 2 -> 3 -> 3 -> ...`) and an infinite loop during verification!
  - Even with the array approach, forgetting `nodes[left].next = None` at the end leaves a cycle between the last two nodes.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Folding a list from both ends is literally just **zipping** the first half with the **reversed** second half. Once you split the list cleanly into two null-terminated halves, the problem reduces to three elementary, bug-resistant routines.
- **State / Invariant:**
  - **Split invariant:** Using `while fast.next is not None and fast.next.next is not None:`, `slow` always lands on the **last node of the first half**:
    - Even length (`n = 2k`): first half has `k` nodes, second half has `k` nodes.
    - Odd length (`n = 2k + 1`): first half has `k + 1` nodes, second half has `k` nodes.
    - In **both** cases, `len(first) >= len(second)` and `len(first) - len(second) <= 1`, with both halves properly terminated by `None` after `slow.next = None`.
  - **Reversal invariant:** At each step, `reversed_head` points to the already-reversed prefix of the second half (terminated by `None`), and `current` points to the untouched suffix.
  - **Merge invariant:** Because `second` is never longer than `first`, iterating `while second is not None:` splices every node of `second` directly after its paired node in `first`. If `n` is odd, the single leftover node at the end of `first` is already pointed to by `second.next` on the final iteration and already terminates at `None`!
- **Transition / Progression:** Split → detach (`slow.next = None`) → reverse detached tail → splice each `second` node between `first` and `first.next` until `second` is exhausted.

---

## 6. Visual Dry Run
Tracing Example 2 (odd length highlights why the extra middle node lands cleanly at the end): `head = [1, 2, 3, 4, 5]`

```text
Initial: 1 -> 2 -> 3 -> 4 -> 5 -> None

=== Phase 1: Find end of first half (while fast.next and fast.next.next) ===
Step 0: slow = 1, fast = 1
Step 1: slow = 2, fast = 3
Step 2: slow = 3, fast = 5   (fast.next is None -> STOP; slow is at 3)

=== Phase 2: Detach (slow.next = None) & Reverse second half ===
Split:   first  = 1 -> 2 -> 3 -> None
         second = 4 -> 5 -> None

Reverse second:
  Init:   reversed_head = None, current = 4
  Iter 1: 4 -> None             | reversed_head = 4, current = 5
  Iter 2: 5 -> 4 -> None        | reversed_head = 5, current = None

Ready to weave:
  first  = 1 -> 2 -> 3 -> None
  second = 5 -> 4 -> None

=== Phase 3: Interleave (while second is not None) ===
Iter 1: first = 1, second = 5 | saved: next_first = 2, next_second = 4
        wire 1 -> 5 -> 2      | advance: first = 2, second = 4
        List: 1 -> 5 -> 2 -> 3 -> None  (remaining second: 4 -> None)

Iter 2: first = 2, second = 4 | saved: next_first = 3, next_second = None
        wire 2 -> 4 -> 3      | advance: first = 3, second = None
        List: 1 -> 5 -> 2 -> 4 -> 3 -> None  (second is None -> STOP!)

Final: 1 -> 5 -> 2 -> 4 -> 3 -> None
```

*(On Example 1 `[1, 2, 3, 4]`, `slow` stops at `2`, giving `1 -> 2 -> None` and reversed `4 -> 3 -> None`; two weave steps produce `1 -> 4 -> 2 -> 3 -> None`.)*

---

## 7. Implementation Blueprint
1. **Base case:** If `head is None` or `head.next is None`, return immediately (nothing to reorder).
2. **Phase 1 (Find middle):** Set `slow = fast = head`. Advance `slow` by 1 and `fast` by 2 while `fast.next is not None` and `fast.next.next is not None`.
3. **Phase 2 (Detach and reverse second half):**
   - Save `current = slow.next`, then sever the link with `slow.next = None`.
   - Initialize `reversed_head = None`. While `current is not None`, save `following = current.next`, point `current.next = reversed_head`, and advance `reversed_head = current`, `current = following`.
4. **Phase 3 (Weave halves):**
   - Set `first = head`, `second = reversed_head`.
   - While `second is not None`: save `next_first = first.next` and `next_second = second.next`, rewire `first.next = second` and `second.next = next_first`, then advance `first = next_first`, `second = next_second`.
5. **Finalize:** Return `None` (the list starting at `head` is now reordered in place).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single node (`[1]`): handled by base case `head.next is None`.
  - Two nodes (`[1, 2]`): `slow` stays at `1`, `second` is `2 -> None`, one weave wires `1 -> 2 -> None` cleanly.
  - Three nodes (`[1, 2, 3]`): `slow` stops at `2`, first is `1 -> 2 -> None`, second is `3 -> None`, one weave yields `1 -> 3 -> 2 -> None`.
- **Implementation traps:**
  - **Forgetting `slow.next = None`:** Leaves the first half pointing into the reversed second half, creating a cycle during the merge phase.
  - **Using `while fast and fast.next:` instead of `while fast.next and fast.next.next:`:** On even lists like `[1, 2, 3, 4]`, `slow` would advance one step too far to `3`, making the first half `[1, 2, 3]` and the second half `[4]`—producing `[1, 4, 2, 3]` only by luck on length 4, and failing on length 6 (`[1, 2, 3, 4, 5, 6]` splits into `[1, 2, 3, 4]` and `[6, 5]`, weaving `1->6->2->5->3->4`, which is wrong since `4` should precede `3`!).
  - **Overwriting `.next` before saving successors:** Always snapshot both `next_first` and `next_second` before mutating either pointer.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `206. Reverse Linked List` | `run 206` | Isolates Phase 2 (iterative in-place reversal) as a standalone problem. |
| `21. Merge Two Sorted Lists` | `run 21` | Practices two-pointer list merging, except choosing by value rather than strict alternation. |
| `141. Linked List Cycle` | `run 141` | Uses the same slow/fast pointer pair, here adapted to stop at the exact midpoint of an acyclic list. |
| `92. Reverse Linked List II` | Not in repo | Reverses a subsegment of a linked list in place and reconnects boundaries without forming cycles. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why do we guard the middle-finding loop with `fast.next and fast.next.next` rather than `fast and fast.next`?
2. What exact bug happens if you forget `slow.next = None` before reversing the second half?
3. During the final interleaving pass, why is `while second is not None:` sufficient for both even- and odd-length lists without an extra cleanup step?

</details>
