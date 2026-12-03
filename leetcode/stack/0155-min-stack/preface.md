# Preface: 155. Min Stack

> **Topic:** `stack` · **Difficulty:** Medium · **Core Pattern:** Augmented Stack (`(value, prefix_min)` Pairs)

---

## 1. Prerequisites & Core Concepts

### Augmented Stack (Prefix-Snapshot Invariant)
- **What it is:** A standard LIFO stack where each stored node carries not only its own value, but also a summary statistic (here, the running minimum) covering all elements from the bottom of the stack up to that node.
- **How it works:** Because a stack only ever adds and removes elements at one end (the top), the elements *below* any given entry never change while that entry is alive. Therefore, the minimum of the entire stack when an element sits on top is permanently fixed at the moment that element is pushed. Storing `(value, prefix_min)` together means popping the top automatically restores the previous minimum in `O(1)` time.
- **Key operations & costs:**
  - `push(val)`: `O(1)` amortized time.
  - `pop()`: `O(1)` time.
  - `top()`: `O(1)` time.
  - `getMin()`: `O(1)` time.
  - Total auxiliary space: `O(n)` for `n` live elements on the stack.
- **Python toolkit:** Uses Python built-ins only — no standard-library imports are needed.
  - A plain `list` stores `(val, minimum)` tuples: `self.entries.append((val, minimum))`, `self.entries.pop()`.
  - Index `[-1]` peeks the top tuple in `O(1)` (`self.entries[-1][0]` for value, `self.entries[-1][1]` for minimum).
  - `min(val, self.entries[-1][1])` computes the new prefix minimum in `O(1)` when the stack is non-empty.

---

## 2. Problem Reframing
- **In plain English:** Design a stack class supporting `push`, `pop`, `top`, and `getMin` (the smallest element currently in the stack) such that **every single method runs in `O(1)` time**.
- **Input → Output:** Implement class `MinStack` with `__init__()`, `push(val: int) -> None`, `pop() -> None`, `top() -> int`, and `getMin() -> int`. `pop`, `top`, and `getMin` are guaranteed to be called only when the stack is non-empty.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Every operation must take `O(1)` time" | Rules out scanning the stack (`O(n)`) and rules out heap/balanced-BST lookups (`O(log n)`). |
| Strictly LIFO updates (`push` and `pop` only at the top) | Every stack prefix `[0..k]` is immutable until popped, so a prefix aggregate stored at index `k` never goes stale. |
| Up to `3 * 10^4` calls; `-2^31 <= val <= 2^31 - 1` | `O(1)` per call keeps runtime tiny; values span full 32-bit signed integers (negative numbers and duplicates are fair game). |

**What this rules out:**
- **Min-heap / Priority Queue:** Inserting and deleting arbitrary elements takes `O(log n)` (plus lazy-deletion bookkeeping for `pop()`), violating the strict `O(1)` constraint.
- **Single scalar `current_min` variable:** Updating on `push` is `O(1)`, but once the minimum element is popped, a single variable has no memory of the *next* smallest element underneath it.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (1 — Linear scan in `getMin`):** Storing values in a plain stack and returning `min(self.stack)` takes `O(n)` per `getMin()` call, violating the `O(1)` requirement (`O(n^2)` over `3 * 10^4` alternating pushes and `getMin` calls).
- **First instinct (2 — Single `current_min` scalar):** Fails immediately on `pop()`.
  ```text
  push(-2) -> stack=[-2],       current_min = -2
  push(0)  -> stack=[-2, 0],    current_min = -2
  push(-3) -> stack=[-2, 0,-3], current_min = -3
  pop()    -> stack=[-2, 0],    current_min = ???  (forgot -2!)
  ```
- **First instinct (3 — Separate `min_stack` pushing only on strict `<`):** Fails on duplicate minima!
  ```text
  push(0) -> stack=[0],       min_stack=[0]
  push(1) -> stack=[0, 1],    min_stack=[0]
  push(0) -> stack=[0, 1, 0], min_stack=[0]   <-- skipped because 0 is not < 0!
  pop()   -> stack=[0, 1],    min_stack=[]    <-- popped the ONLY 0! getMin() crashes!
  ```
  Storing `(val, prefix_min)` per element (or using `<=` in a second stack) avoids this completely.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** A stack's history is linear and rewindable — `pop()` literally rewinds the stack to the exact state it was in before the last `push()`. If each stack slot snapshots the minimum as of that slot, rewinding the stack rewinds the minimum for free.
- **State / Invariant:** For every index `k` in `self.entries`, `self.entries[k] == (val_k, min_k)` where:
  - `val_k` is the `k`-th pushed value, and
  - `min_k == min(val_0, val_1, ..., val_k)` is the minimum of all elements from the bottom of the stack through index `k`.
- **Transition / Progression:**
  - `push(val)`: If `entries` is empty, `min_k = val`; otherwise `min_k = min(val, entries[-1][1])`. Appending `(val, min_k)` preserves the invariant at the new top without touching any element below.
  - `pop()`: Removing the top tuple exposes the previous top `(val_{k-1}, min_{k-1})`, whose `min_{k-1}` is already guaranteed to be `min(val_0..val_{k-1})`.
  - `top()` / `getMin()`: Read `entries[-1][0]` / `entries[-1][1]` directly.

---

## 6. Visual Dry Run
Using Example 1:
`operations = ["MinStack","push","push","push","getMin","pop","top","getMin"]`
`arguments  = [[],        [-2],  [0],   [-3],  [],      [],   [],   []      ]`

| Step | Operation | Computation | Stack `entries` `(val, prefix_min)` | Output |
| --- | --- | --- | --- | --- |
| 1 | `MinStack()` | Init empty | `[]` | `null` |
| 2 | `push(-2)` | Empty → `min = -2` | `[(-2, -2)]` | `null` |
| 3 | `push(0)` | `min(0, -2) = -2` | `[(-2, -2), (0, -2)]` | `null` |
| 4 | `push(-3)` | `min(-3, -2) = -3` | `[(-2, -2), (0, -2), (-3, -3)]` | `null` |
| 5 | `getMin()` | Top's second field | `[(-2, -2), (0, -2), (-3, -3)]` | **`-3`** |
| 6 | `pop()` | Drop `(-3, -3)` *(restores `-2`!)* | `[(-2, -2), (0, -2)]` | `null` |
| 7 | `top()` | Top's first field | `[(-2, -2), (0, -2)]` | **`0`** |
| 8 | `getMin()` | Top's second field | `[(-2, -2), (0, -2)]` | **`-2`** |

Key decision at Step 6: popping `(-3, -3)` needs zero repair logic because `(0, -2)` already preserved the minimum of `[-2, 0]`.

---

## 7. Implementation Blueprint
1. **Initialize (`__init__`):** Create one list `self.entries = []` to hold `(value, prefix_min)` tuples.
2. **Push (`push(val)`):**
   - Compute `minimum = min(val, self.entries[-1][1])` if `self.entries` is non-empty, else `val`.
   - Append `(val, minimum)` to `self.entries`.
3. **Pop (`pop()`):** Remove and discard the top tuple from `self.entries`.
4. **Queries (`top()`, `getMin()`):**
   - `top()` returns `self.entries[-1][0]`.
   - `getMin()` returns `self.entries[-1][1]`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - **Duplicate minima:** Pushing `-5, -5, -5` and popping once or twice must keep reporting `-5` until the very last `-5` is removed. The pair-stack handles this automatically.
  - **Emptying and refilling the stack:** After popping down to empty, the next `push(val)` must NOT compare `val` against a stale cached minimum — checking `if self.entries` ensures `minimum = val`.
  - **Extreme 32-bit values:** `val = -2^31` or `2^31 - 1` (e.g., do not initialize a sentinel minimum to `0` or `10^9`).
- **Implementation traps:**
  - **Mixing up tuple indices:** Returning `self.entries[-1][1]` in `top()` or `[0]` in `getMin()` is a quick typo; double-check `(value, prefix_min)` order consistently across `push`, `top`, and `getMin`.
  - **Using a strict `<` check in a two-stack variant:** If you ever choose a separate `min_stack` to save constant space on non-decreasing pushes, you *must* push when `val <= min_stack[-1]` (not `<`), otherwise popping a duplicate minimum corrupts `min_stack`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `895. Maximum Frequency Stack` | Not in repo | Another `O(1)` augmented stack design, combining per-frequency stacks with a `max_freq` tracker. |
| `901. Online Stock Span` | Not in repo | Also stores augmented `(value, summary)` pairs on a stack to answer queries in `O(1)` amortized time. |
| `239. Sliding Window Maximum` | `run 239` | Tracks rolling extrema over a FIFO window; because elements leave from the *front* instead of the top, prefix snapshots fail and a monotonic deque is needed. |
| `380. Insert Delete GetRandom O(1)` | Not in repo | Classic `O(1)` data-structure design problem pairing a dynamic array with auxiliary metadata. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does storing `(value, prefix_min)` work for a stack in `O(1)` time, whereas the same prefix-snapshot trick would fail for a FIFO queue?
2. What goes wrong if you use a second `min_stack` and only push when `val < min_stack[-1]` instead of `val <= min_stack[-1]`?
3. What must `push(val)` do differently when the stack has been popped all the way back to empty?

</details>
