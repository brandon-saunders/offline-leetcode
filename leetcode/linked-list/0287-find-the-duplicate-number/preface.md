# Preface: 287. Find the Duplicate Number

> **Topic:** `linked-list` · **Difficulty:** Medium · **Core Pattern:** Floyd's Cycle Detection (Implicit Linked List)

---

## 1. Prerequisites & Core Concepts
### Functional Graph & Floyd's Tortoise and Hare Algorithm
- **What it is:** Any array `nums` of length `n + 1` with values in `1..n` defines a directed graph where every index `i` has out-degree 1, pointing to node `nums[i]` (`i -> nums[i]`). That makes the array an **implicit singly linked list** with a guaranteed cycle.
- **How it works:** By the **Pigeonhole Principle**, mapping `n + 1` indices (`0..n`) into `n` possible targets (`1..n`) forces at least two distinct indices to point to the same target value—the duplicate. Because `0` is never a value in `nums`, index `0` has in-degree `0` (it sits strictly outside any cycle), so following `i -> nums[i]` from `0` traces a tail leading into a cycle whose **entrance node** has in-degree `>= 2`—precisely the duplicated number. Floyd's algorithm locates this entrance in two phases:
  - **Phase 1 (Meet in cycle):** Move `slow` by 1 step (`nums[slow]`) and `fast` by 2 steps (`nums[nums[fast]]`) until `slow == fast`.
  - **Phase 2 (Find entrance):** Start a second pointer `entrance` at `0` while keeping `slow` at the meeting point, and move both 1 step at a time until `entrance == slow`.
- **Key operations & costs:**

| Operation | Time | Space | Notes |
| --- | --- | --- | --- |
| Advance pointer 1 step (`p = nums[p]`) | `O(1)` | `O(1)` | Array lookup acts as `node.next` |
| Phase 1 (find meeting point) | `O(n)` | `O(1)` | `fast` closes the gap by 1 per step inside the cycle |
| Phase 2 (find cycle entrance) | `O(n)` | `O(1)` | Advances exactly the tail length `F` steps |
| Overall Floyd's algorithm | `O(n)` | `O(1)` | Strictly read-only on `nums` |

- **Python toolkit:**
  No standard-library imports are needed—this problem uses only Python's built-in integer indexing (`nums[i]`), scalar variables (`slow`, `fast`, `entrance`), and `while` loops. Because Phase 1 starts with `slow == fast == 0`, a `while True:` loop with a post-step `if slow == fast: break` simulates a do-while loop cleanly.

---

## 2. Problem Reframing
- **In plain English:** You have `n + 1` integers drawn exclusively from `1..n`, with exactly one distinct value repeated (possibly more than twice). Find that repeated value without modifying the array and using only `O(1)` extra memory.
- **Input → Output:** Given `nums: list[int]` of length `n + 1` with `1 <= nums[i] <= n`, return the unique duplicated integer `d` (`1 <= d <= n`). A valid duplicate is always guaranteed to exist.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "`n + 1` entries, each between `1` and `n` inclusive" | Every value is a valid array index in `1..n`, so `i -> nums[i]` never goes out of bounds and index `0` is guaranteed to be outside any cycle. |
| "leave `nums` unchanged and use only constant extra space" | Eliminates hash sets (`O(n)` space), sorting (`O(n)` space or mutates input), and negative sign-marking (mutates input). |
| `1 <= n <= 10^5` + follow-up asking for linear time | Rules out `O(n^2)` pairwise checks and pushes past `O(n log n)` binary search on value range to an `O(n)` pointer algorithm. |
| "it can occur two or more times" | Eliminates sum/XOR tricks that assume every other number from `1..n` appears exactly once. |

**What this rules out:**
- **Hash set (`seen`) / frequency array:** `O(n)` time, but violates `O(1)` extra space.
- **In-place negative sign-flipping or cyclic sort:** `O(n)` time and `O(1)` space, but violates the read-only requirement ("leave `nums` unchanged").
- **Sum formula (`sum(nums) - n*(n+1)//2`) or XOR cancellation:** Breaks whenever the duplicate appears 3+ times (leaving other numbers in `1..n` absent).

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Compute `sum(nums) - n * (n + 1) // 2` (or XOR all elements with `1..n`), assuming `nums` contains every number `1..n` once plus one extra copy of the duplicate.
- **Counterexample / Bottleneck:**
  - Consider `nums = [2, 2, 2]` (`n = 2`, duplicate is `2`, while `1` is missing) or Example 3 `nums = [3, 3, 3, 3, 3]` (`n = 4`).
  - **Sum formula on `[2, 2, 2]`:** `sum(nums) - 2*3//2 = 6 - 3 = 3`, which isn't even in `1..2` (expected `2`).
  - **XOR trick on `[2, 2, 2]`:** `(2 ^ 2 ^ 2) ^ (1 ^ 2) = 2 ^ 3 = 1` (expected `2`).
  - Meanwhile, binary search on the value range `1..n` (counting elements `<= mid`) is correct and `O(1)` space without mutating `nums`, but runs in `O(n log n)` time rather than optimal `O(n)`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Don't look at `nums` as an unordered bag of numbers—look at it as a linked list where `next(i) = nums[i]`. Every node has exactly one outgoing edge, and the duplicate value `d` is the unique node reachable by **two or more** incoming edges along the path from `0`—which makes `d` the **exact entry point of the cycle**.
- **State / Invariant:** Let:
  - `F` = distance from `0` to the cycle entrance `d` (always `>= 1`, because `nums[0] >= 1 != 0`).
  - `C` = cycle length.
  - `a` = distance from `d` forward to the Phase 1 meeting point (`0 <= a < C`).
  When `slow` and `fast` first meet after `t` steps:
  - `slow` has traveled `t = F + a + m1 * C` steps.
  - `fast` has traveled `2t = F + a + m2 * C` steps.
  - Subtracting gives `t = (m2 - m1) * C`, so `F + a` is an exact multiple of `C` (`F + a = k * C`), meaning `F = k * C - a`.
- **Transition / Progression:**
  - In **Phase 1**, `slow` moves 1 step and `fast` moves 2 steps per iteration. Once `slow` enters the cycle, `fast` is already inside and reduces the circular distance behind `slow` by 1 each step, guaranteeing a meeting within at most `C` steps after `slow` enters.
  - In **Phase 2**, starting `entrance = 0` and leaving `slow` at the meeting point (offset `a` past `d`), advancing both by `F` steps moves `entrance` to `d` and moves `slow` to offset `(a + F) mod C = (k * C) mod C = 0`—which is also `d`! They are guaranteed to meet for the very first time right at the cycle entrance `d`.

---

## 6. Visual Dry Run
Tracing Example 1: `nums = [1, 3, 4, 2, 2]`

```text
Index:  0   1   2   3   4
Value:  1   3   4   2   2

Implicit graph (i -> nums[i]):
  0 -> 1 -> 3 -> 2 <-> 4     (tail F = 3, cycle C = 2, entrance = 2)

Phase 1 (find meeting point; start slow = 0, fast = 0):
  Step 1: slow = nums[0] = 1,   fast = nums[nums[0]] = nums[1] = 3   (1 != 3)
  Step 2: slow = nums[1] = 3,   fast = nums[nums[3]] = nums[2] = 4   (3 != 4)
  Step 3: slow = nums[3] = 2,   fast = nums[nums[4]] = nums[2] = 4   (2 != 4)
  Step 4: slow = nums[2] = 4,   fast = nums[nums[4]] = nums[2] = 4   (4 == 4 -> MEET!)

Phase 2 (find entrance; reset entrance = 0, keep slow = 4):
  Step 1: entrance = nums[0] = 1,   slow = nums[4] = 2   (1 != 2)
  Step 2: entrance = nums[1] = 3,   slow = nums[2] = 4   (3 != 4)
  Step 3: entrance = nums[3] = 2,   slow = nums[4] = 2   (2 == 2 -> MEET at entrance!)

Return 2.
```

Key observation: the Phase 1 meeting point (`4`) is *not* necessarily the duplicate—`4` just sits inside the cycle (`a = 1` step past entrance `2`). Phase 2 is essential to walk both pointers to the true entrance (`2`).

---

## 7. Implementation Blueprint
1. **Initialize:** Set `slow = 0` and `fast = 0` (index `0` is guaranteed to lie outside the cycle because all values are in `1..n`).
2. **Phase 1 loop (find meeting point):** Repeat unconditionally:
   - Advance `slow` one hop: `slow = nums[slow]`.
   - Advance `fast` two hops: `fast = nums[nums[fast]]`.
   - Break as soon as `slow == fast`.
3. **Phase 2 loop (locate cycle entrance):** Set `entrance = 0` while leaving `slow` at the meeting index. While `entrance != slow`:
   - Advance both one hop: `entrance = nums[entrance]` and `slow = nums[slow]`.
4. **Finalize:** Return `entrance` (the cycle entrance, which equals the duplicated value).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - **Minimum size `n = 1` (`nums = [1, 1]`):** `0 -> 1 -> 1` (self-loop at `1`). Phase 1 meets at `1` on step 1 (`slow = 1, fast = 1`); Phase 2 takes 1 step (`entrance = 1, slow = 1`) and returns `1`.
  - **All elements identical (`[3, 3, 3, 3, 3]`):** `0 -> 3 -> 3` (self-loop at `3`). Indices `1, 2, 4` are disconnected components and never visited—the walk from `0` still hits `3` cleanly.
  - **Disconnected extra cycles (e.g. `[2, 1, 3, 3]`):** `1 -> 1` is a separate cycle not reachable from `0`, while `0 -> 2 -> 3 -> 3` reaches the duplicate `3`. Starting at `0` is critical because `0` is the only index guaranteed not to lie inside a non-duplicate cycle.
- **Implementation traps:**
  - **Returning the Phase 1 meeting point directly:** On `[1, 3, 4, 2, 2]`, Phase 1 meets at `4`, not `2`. Always run Phase 2.
  - **Checking `while slow != fast:` before advancing in Phase 1:** Since both start at `0`, the loop would skip immediately and Phase 2 would return `0`. Advance first, then check equality.
  - **Starting at `nums[0]` instead of `0` with mismatched offsets:** If you initialize `slow = nums[0]` and `fast = nums[nums[0]]`, remember `entrance` in Phase 2 must still start at `0` (not `nums[0]`), or the `F + a = k * C` alignment breaks! Starting both at `0` with a do-while avoids all offset mistakes.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `141. Linked List Cycle` | `run 141` | Uses only Phase 1 of Floyd's algorithm on explicit `ListNode` objects to detect whether a cycle exists. |
| `142. Linked List Cycle II` | Not in repo | Exact same two-phase Floyd's cycle-entrance algorithm, applied to explicit linked list pointers rather than array indices. |
| `202. Happy Number` | `run 202` | Another implicit functional graph where Floyd's slow/fast pointers detect a cycle in `O(1)` space without a hash set. |
| `442. Find All Duplicates in an Array` | Not in repo | Similar `1..n` index-value domain, but allows mutating the array in place to find *all* duplicates rather than just one read-only duplicate. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why must index `0` lie strictly outside any cycle in the `i -> nums[i]` functional graph, and why is starting from `0` essential?
2. Algebraically, why are `entrance` (starting at `0`) and `slow` (starting at the Phase 1 meeting point) guaranteed to meet at the cycle entrance when both move 1 step at a time?
3. Give a minimal input where `sum(nums) - n * (n + 1) // 2` returns the wrong answer for this problem.

</details>
