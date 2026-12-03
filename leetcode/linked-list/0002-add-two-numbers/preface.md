# Preface: 2. Add Two Numbers

> **Topic:** `linked-list` · **Difficulty:** Medium · **Core Pattern:** Digit-by-Digit Traversal with Sentinel Node & Carry

---

## 1. Prerequisites & Core Concepts

### Singly Linked List & Sentinel (Dummy) Head
- **What it is:** A chain of `ListNode` objects where each node holds a single digit (`val`) and a pointer (`next`) to the next node. A **sentinel (dummy) node** is a throwaway placeholder placed before the true head of a newly built output list.
- **How it works:** When constructing a linked list iteratively, the first appended node would normally require a special `if head is None` branch. Starting with `sentinel = ListNode()` and a moving `end = sentinel` tail pointer means *every* output node—including the very first—is attached uniformly via `end.next = new_node`, and the real answer is simply `sentinel.next`.
- **Key operations & costs:**
  - Read current node / advance pointer (`node.val`, `node = node.next`): `O(1)`
  - Append a node to the output tail (`end.next = ListNode(d); end = end.next`): `O(1)`
  - Random access to the `i`-th node: `O(i)` (not needed here—sequential scan suffices)
- **Python toolkit:**
  - No standard-library imports are needed; Python built-ins cover everything cleanly.
  - `total // 10` extracts the carry (`0` or `1` when adding two base-10 digits plus a prior carry, since `9 + 9 + 1 = 19`), and `total % 10` extracts the digit to store.
  - Built-in `divmod(total, 10)` computes `(carry, digit)` in a single call if you prefer tuple unpacking.
  - Guard against exhausted lists with explicit `is not None` checks (e.g., `l1.val if l1 is not None else 0`) rather than truthiness alone so your intent is unmistakable when reading node references.

### Grade-School Column Addition (Least Significant Digit First)
- **What it is:** Adding two base-10 numbers column by column from the units place upward, forwarding any overflow (`>= 10`) as a `carry` into the next column.
- **How it works:** Each column depends *only* on the two digits at that place value and the incoming `carry` from the immediately preceding column. Because the input linked lists already store digits in **reverse order** (units at the head), a single synchronized forward pass aligns matching place values automatically—no reversal or stack is required.
- **Key operations & costs:**
  - Per-column addition and carry update: `O(1)`
  - Total columns processed for lists of lengths `m` and `n`: at most `max(m, n) + 1` (the `+1` accounts for a final carry)

---

## 2. Problem Reframing
- **In plain English:** You are given two non-negative integers represented as singly linked lists with their digits stored backward (ones digit at the head). Add the two numbers and return their sum in the exact same backward linked-list format.
- **Input → Output:** Two non-empty singly linked lists `l1` and `l2` (each digit `0..9`, no leading zeros except `[0]` itself) → head of a new singly linked list representing `l1 + l2` from least significant digit to most significant digit.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "least significant digit first" (reverse order) | Input order *already* matches the direction of carry propagation; iterate forward once instead of reversing or using a stack. |
| "Each input has between 1 and 100 nodes" | Numbers can have up to 100 digits—far larger than 64-bit integers (`~19` digits). Digit-by-digit arithmetic avoids integer overflow and stays `O(max(m, n))` time, `O(1)` auxiliary space. |
| Two lists may have different lengths (Example 3: 7 nodes vs. 4 nodes) | You cannot stop when the shorter list ends; treat an exhausted list as contributing `0` while continuing until both lists *and* `carry` are exhausted. |
| Sum can have one more digit than the longer input (`9999999 + 9999`) | Loop condition must include `or carry` so a trailing carry produces a final `1` node. |

**What this rules out:**
- **Reversing the lists first:** Only needed if digits were given *most* significant digit first. Here the units digit is already at the head.
- **Converting to fixed-width integers:** Overflows in 32/64-bit languages for 100-digit inputs, and even in Python's arbitrary-precision `int`, building big integers takes `O(max(m, n))` extra memory and misses the pointer-manipulation point of the problem.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Traverse `l1` and `l2` to assemble two Python integers (`num1`, `num2`), compute `total = num1 + num2`, and slice digits back out with `% 10` and `// 10` to build the output list.
- **Counterexample / Bottleneck:**
  - **Overflow & Extra Space:** With 100-node lists (`10^99`), fixed-width 64-bit integers overflow immediately (`2^63 - 1 ≈ 9.22 × 10^18`). Even in Python, big-integer arithmetic allocates `O(max(m, n))` extra memory and requires special-casing `total == 0` (since a `while total > 0` loop produces an empty list instead of `[0]`).
  - **Subtle single-pass bug:** Another common trap is writing `while l1 and l2:` and trying to bolt on the remaining list afterward without propagating `carry`. On `l1 = [9, 9]`, `l2 = [1]`, naive tail attachment forgets to carry through the remaining `9`s, producing `[0, 9]` instead of `[0, 0, 1]`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Treat `None` as an infinite stream of leading zeros, and treat a non-zero `carry` as one more pending column. Under that view, one unified loop handles matching lengths, mismatched lengths, and a final overflow digit without any special cases.
- **State / Invariant:** At the start of every loop iteration:
  - `sentinel.next .. end` holds the exact, finalized digits of the sum for all lower place values already processed.
  - `l1` and `l2` point to the next unprocessed digit at the current place value (or `None` if that number has no higher digits).
  - `carry ∈ {0, 1}` is the exact carry-in coming out of the previous place value.
- **Transition / Progression:** Each step forms `total = carry + val(l1) + val(l2)`, appends `ListNode(total % 10)` to `end`, updates `carry = total // 10`, and advances whichever of `l1`, `l2` are non-`None`. Because at least one list advances—or `carry` drops from `1` to `0` once both lists are `None`—the loop is guaranteed to terminate in at most `max(m, n) + 1` steps.

---

## 6. Visual Dry Run
Trace on **Example 1**: `l1 = [2, 4, 3]` (342), `l2 = [5, 6, 4]` (465). Expected: `[7, 0, 8]` (807).

```text
Init: sentinel -> None, end = sentinel, carry = 0

Step | l1   | l2   | carry_in | total = c + d1 + d2 | digit | carry_out | Output list (sentinel.next)
-----+------+------+----------+---------------------+-------+-----------+----------------------------
  1  | 2    | 5    | 0        | 0 + 2 + 5 = 7       | 7     | 0         | 7
  2  | 4    | 6    | 0        | 0 + 4 + 6 = 10      | 0     | 1  <--    | 7 -> 0
  3  | 3    | 4    | 1        | 1 + 3 + 4 = 8       | 8     | 0         | 7 -> 0 -> 8
  4  | None | None | 0        | loop terminates     | -     | -         | return 7 -> 0 -> 8
```

Key decision at **Step 2**: `4 + 6 = 10` splits into `digit = 0` and `carry = 1`, which rolls cleanly into Step 3 (`1 + 3 + 4 = 8`). If Step 3 had summed to `10` instead (e.g., `5 + 4 + 1`), Step 4 would still run because `carry == 1`, appending a final `1` node before `carry` resets to `0`.

---

## 7. Implementation Blueprint
1. **Initialize:** Create a dummy `sentinel` node, set `end = sentinel` to track the tail of the result list, and set `carry = 0`.
2. **Main loop:** Continue while `l1` is not `None`, OR `l2` is not `None`, OR `carry` is non-zero.
3. **Accumulate column sum:** Start `total` at `carry`. If `l1` is not `None`, add `l1.val` to `total` and advance `l1` to `l1.next`. Do the same independently for `l2`.
4. **Emit digit & advance tail:** Update `carry` to `total // 10`, create a new node with `total % 10`, attach it to `end.next`, and move `end` forward to that new node.
5. **Finalize:** Return `sentinel.next` as the head of the resulting sum list.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Both inputs are zero (`l1 = [0], l2 = [0]`): Loop runs once with `total = 0`, returning `[0]` without needing a special case.
  - Final carry overflow (`l1 = [9, 9], l2 = [1]` or Example 3): Output is one node longer than the longer input.
  - Single-node vs. 100-node input: Shorter list hits `None` early, while `carry` may ripple across dozens of `9`s in the longer list.
- **Implementation traps:**
  - **Omitting `or carry` from the `while` condition:** Drops the leading `1` on inputs like `[5] + [5]` (returns `[0]` instead of `[0, 1]`).
  - **Advancing `l1` / `l2` unconditionally:** Raises `AttributeError: 'NoneType' object has no attribute 'next'` when lists have different lengths.
  - **Forgetting to advance `end = end.next`:** Repeatedly overwrites `sentinel.next`, returning only the very last digit.
  - **Returning `sentinel` instead of `sentinel.next`:** Prepends an unwanted leading `0` node to every answer.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `21. Merge Two Sorted Lists` | `run 21` | Also traverses two singly linked lists in parallel using a sentinel + tail pointer, but splices existing nodes in sorted order rather than creating summed digit nodes. |
| `66. Plus One` | `run 66` | Same base-10 carry-propagation mechanics (including carry creating an extra digit), but on a most-significant-digit-first array instead of a reversed linked list. |
| `43. Multiply Strings` | `run 43` | Extends digit-by-digit schoolbook arithmetic with carry tracking from addition to full multi-digit multiplication. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why are the three parts of the loop condition (`l1 is not None`, `l2 is not None`, and `carry`) *all* necessary? Give a tiny input that breaks if you drop `or carry`.
2. What two invariants do `sentinel` and `end` maintain, and why does `sentinel` eliminate special-case code?
3. What is the maximum possible value of `total` in any single iteration, and why does that guarantee `carry` is always `0` or `1`?

</details>
