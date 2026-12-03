# Preface: 25. Reverse Nodes in k-Group

> **Topic:** `linked-list` · **Difficulty:** Hard · **Core Pattern:** Iterative In-Place Sublist Reversal with Lookahead & Sentinel

---

## 1. Prerequisites & Core Concepts

### Iterative In-Place Linked List Reversal
- **What it is:** Reversing the direction of `.next` pointers across a contiguous segment of a singly linked list using three moving pointers (`previous`, `current`, `following`) in `O(1)` extra space.
- **How it works:** At each node `current`, you first save `following = current.next` (so you don't lose the rest of the list), flip `current.next = previous`, then slide both pointers forward (`previous = current`, `current = following`).
- **Key operations & costs:**
  - Reverse a segment of `k` nodes in place: `O(k)` time, `O(1)` space
  - Look ahead `k` steps to verify a full group exists: `O(k)` time, `O(1)` space

### Group Boundary Stitching with a Sentinel Node
- **What it is:** Partitioning a linked list into consecutive `k`-node blocks, where each block is bounded on the left by `before` (the tail of the previous reversed block, starting at `sentinel`) and on the right by `after` (the head of the next unreversed block).
- **How it works:**
  - A `sentinel` before `head` ensures the very first group has a `before` pointer just like every later group, so updating the new list head requires no special case.
  - Naming the four boundary anchors—`before`, `first` (`before.next`), `last` (`k` steps from `before`), and `after` (`last.next`)—turns a tangle of pointer rewires into two crisp facts:
    1. Initializing `previous = after` during the `k`-node reversal automatically connects the group's new tail (`first`) to `after`.
    2. Setting `before.next = last` connects the preceding group to the group's new head (`last`), and `before = first` advances `before` to the exact predecessor of the next group.
- **Python toolkit:**
  - No standard-library imports are needed; Python built-ins (`ListNode`, `None`, `range`) suffice.
  - Use identity checks (`while current is not after:` and `if last is None:`) because `after` can itself be `None` when a group ends cleanly at the tail of the list.

---

## 2. Problem Reframing
- **In plain English:** Walk through a singly linked list in consecutive chunks of `k` nodes, reversing the actual node links inside every complete chunk of size `k`. If fewer than `k` nodes are left at the end, leave them untouched in their original order.
- **Input → Output:** Head `head` of a singly linked list (`1 <= k <= n <= 5000`) and group size `k` → head of the modified list after reversing every complete `k`-node group in place without modifying node values.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Change links, not the values stored in nodes" | Rules out swapping `node.val` in place or rebuilding values from an array; you must rewire `.next` pointers. |
| "Leave any final group with fewer than `k` nodes in its original order" | You *must* look ahead `k` nodes to confirm a full group exists **before** reversing any link in that group. |
| "Follow-up: Can you use `O(1)` extra memory?" | Rules out both collecting nodes into an array (`O(n)` space) and recursive group reversal (`O(n / k)` call stack). Use iterative in-place reversal. |
| `1 <= k <= n <= 5000` | Visiting each node twice (once for lookahead, once for reversal) gives `O(n)` time (`<= 10,000` pointer steps), well within limits. |

**What this rules out:**
- **Recursive `reverseKGroup`:** Clean to write, but uses `O(n / k)` stack frames—when `k = 1` or `k = 2` and `n = 5000`, it uses up to `5000` frames (failing `O(1)` extra space and even risking Python's default recursion limit of `1000`!).
- **Reversing without lookahead first:** Forces you to detect a short tail mid-reversal and then reverse it *back* a second time, adding complexity and edge-case bugs.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:**
  1. Dump all node references into a Python list, reverse every `k`-slice (`nodes[i:i+k] = reversed(...)`), and relink—or write a recursive solution.
  2. Or try iterative reversal *without* saving all four boundary pointers (`before`, `first`, `last`, `after`), or advancing `before = last` instead of `before = first`.
- **Counterexample / Bottleneck:**
  - **Array / Recursion approaches:** Violate the `O(1)` extra-space follow-up (`O(n)` array or up to `5000` recursion frames when `k = 1`, which throws `RecursionError` in Python!).
  - **Advancing `before = last` instead of `before = first`:** On `head = [1, 2, 3, 4, 5], k = 2`, after reversing `[1, 2]` into `2 -> 1 -> 3 -> ...`, `last` is node `2` (the new *head* of the group), whereas `first` is node `1` (the new *tail*). Setting `before = last` puts `before` back at `2` so the next lookahead sees `[1, 3]` instead of `[3, 4]`, scrambling the list into a broken chain!
  - **Stopping reversal at `current is not None` instead of `current is not after`:** Reverses the entire rest of the list in one shot instead of stopping at the end of the `k`-node group.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Before touching a single `.next` pointer in a group, freeze all four boundary landmarks:
  `before -> [ first -> ... -> last ] -> after`
  Once those four nodes are pinned, reversing the bracketed slice simply flips its arrows so `last` becomes the new front and `first` becomes the new back. Starting the reversal with `previous = after` hooks `first.next = after` for free on the very first step of the inner loop!
- **State / Invariant:** At the start of every outer loop iteration:
  - Every complete `k`-node group prior to `before` is already reversed and linked in its final order starting from `sentinel.next`.
  - `before` points to the tail of the last completed group (initially `sentinel`), so `before.next` is the first node of the next candidate group.
  - All nodes from `before.next` onward remain untouched in their original order.
- **Transition / Progression:**
  1. Walk `last` forward `k` steps from `before`. If `last` hits `None`, fewer than `k` nodes remain—terminate immediately and return `sentinel.next`.
  2. Pin `first = before.next` and `after = last.next`.
  3. Reverse `[first .. last]` by setting `previous = after`, `current = first`, looping `while current is not after`.
  4. Reattach the front via `before.next = last`, and advance `before = first` (since `first` is now the tail of the reversed group, sitting immediately before `after`).

---

## 6. Visual Dry Run
Trace on **Example 1**: `head = [1, 2, 3, 4, 5]`, `k = 2`. Expected: `[2, 1, 4, 3, 5]`.

```text
Init: S -> 1 -> 2 -> 3 -> 4 -> 5 -> None
      before = S

--- Group 1 ---
Lookahead k = 2 from before (S):  S -> [1] -> [2]   ==> last = 2 (full group!)
Anchors:  before = S,  first = 1,  last = 2,  after = 3

Reverse [1, 2] with prev = after (3), curr = 1:
  iter 1 (curr=1): save next=2 | 1.next = 3 | prev=1, curr=2
  iter 2 (curr=2): save next=3 | 2.next = 1 | prev=2, curr=3 (== after, STOP)

Stitch & advance:
  before.next = last  (S.next = 2)
  before = first      (before = 1)
List now: S -> 2 -> 1 -> 3 -> 4 -> 5 -> None
                    ^before

--- Group 2 ---
Lookahead k = 2 from before (1):  1 -> [3] -> [4]   ==> last = 4 (full group!)
Anchors:  before = 1,  first = 3,  last = 4,  after = 5

Reverse [3, 4] with prev = after (5), curr = 3:
  iter 1 (curr=3): save next=4 | 3.next = 5 | prev=3, curr=4
  iter 2 (curr=4): save next=5 | 4.next = 3 | prev=4, curr=5 (== after, STOP)

Stitch & advance:
  before.next = last  (1.next = 4)
  before = first      (before = 3)
List now: S -> 2 -> 1 -> 4 -> 3 -> 5 -> None
                              ^before

--- Group 3 ---
Lookahead k = 2 from before (3):  step 1 -> 5, step 2 -> None!
Fewer than k nodes remain -> STOP immediately without modifying [5].

Return sentinel.next:  2 -> 1 -> 4 -> 3 -> 5 -> None
```

Key decision in **Group 1 & 2**: Initializing `previous = after` wires `1.next = 3` and `3.next = 5` automatically during the first step of each reversal, so only *one* post-loop pointer update (`before.next = last`) is needed to splice the group back in!

---

## 7. Implementation Blueprint
1. **Initialize:** Create `sentinel` pointing to `head`, and set `before = sentinel`.
2. **Outer loop (per group):** Repeat indefinitely:
   - **Lookahead:** Start `last = before` and step `last = last.next` exactly `k` times. If `last` becomes `None` during any step, fewer than `k` nodes remain—return `sentinel.next`.
   - **Pin group boundaries:** Save `after = last.next` and `first = before.next`.
   - **Reverse group in place:** Initialize `previous = after` and `current = first`. While `current is not after`, save `following = current.next`, flip `current.next = previous`, and advance `previous = current`, `current = following`.
   - **Stitch & advance:** Set `before.next = last` to point the previous group at the new head, then set `before = first` so `before` sits at the new tail ready for the next group.
3. **Finalize:** Loop returns `sentinel.next` as soon as fewer than `k` nodes remain (including when `0` nodes remain).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `k = 1`: Every 1-node group "reverses" in place (`first == last`, `1.next = after`, `before.next = last`), returning the list unchanged in `O(n)` time and `O(1)` space—note how recursion would hit `n = 5000` stack depth here!
  - `k == n` (entire list is one group): `after` is `None` on Group 1, `while current is not after` behaves identically to `while current is not None`, and Group 2 immediately exits on step 1 of lookahead (`last = before.next` is `None`).
  - `n` is an exact multiple of `k` (no leftover tail): The final lookahead hits `None` on its very first step (`before.next is None`), returning `sentinel.next` cleanly.
- **Implementation traps:**
  - **Checking `if last is None` *before* stepping vs. *after* stepping:** Since `last` starts at `before` (which is never `None`), you must step `last = last.next` first and *then* check `if last is None: return sentinel.next` inside the `k`-iteration loop.
  - **Not saving `after = last.next` before reversing:** Reversing flips `last.next` to point backward, destroying the link to the rest of the list and causing an infinite loop!
  - **Advancing `before = last` instead of `before = first`:** After reversal, `first` is the new tail of the group; `last` is the new head.
  - **Using `current != after` vs. `current is not after`:** Always use `is not` for node identity in Python (safe even if custom `__eq__` ever existed, and idiomatic when `after` may be `None`).

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `206. Reverse Linked List` | `run 206` | The exact 3-pointer iterative reversal primitive that runs inside each `k`-node block here. |
| `92. Reverse Linked List II` | Not in repo | Reverses a *single* sublist `[left, right]` in place using the same `before` / `after` boundary-stitching technique without repeating across groups. |
| `143. Reorder List` | `run 143` | Combines linked-list midpoint finding with in-place reversal of a sublist and pointer interleaving. |
| `61. Rotate List` | Not in repo | Another `O(1)`-space pointer-rewiring problem that locates exact block boundaries before cutting and reattaching segments. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why must you save `after = last.next` *before* starting the reversal loop, and what neat shortcut does initializing `previous = after` give you?
2. After reversing a group `[first .. last]`, which pointer (`first` or `last`) becomes `before.next`, and which one becomes the new `before` for the next iteration?
3. Why does the iterative solution strictly outperform the recursive solution on this problem's constraints (`1 <= k <= n <= 5000`)?

</details>
