# Preface: 295. Find Median from Data Stream

> **Topic:** `heap-and-priority-queue` · **Difficulty:** Hard · **Core Pattern:** Two Heaps (Max-Heap + Min-Heap Balance)

---

## 1. Prerequisites & Core Concepts
### Dual Heaps (Complementary Max-Heap & Min-Heap)
- **What it is:** A pair of priority queues that partition a dynamic dataset into two halves: a **max-heap** (`lower`) holding the smaller half and a **min-heap** (`upper`) holding the larger half.
- **How it works:** Because a max-heap exposes its largest value in `O(1)` and a min-heap exposes its smallest value in `O(1)`, placing them "back-to-back" exposes the exact boundary between the two halves — the one or two middle elements that define the median.
- **Key operations & costs:**
  - Read boundary elements (`-lower[0]`, `upper[0]`): `O(1)`
  - Insert and rebalance (`heappush` / `heappop` a constant number of times): `O(log n)`
  - Total space across both heaps: `O(n)`
- **Python toolkit:**
```python
from heapq import heappush, heappop
```
  - Python's `heapq` only provides a **min-heap**. To simulate a **max-heap** for `lower`, negate values on insertion (`heappush(self.lower, -num)`) and negate them back when reading (`-self.lower[0]`) or popping (`-heappop(self.lower)`).
  - Always use float division (`/ 2`) or `float(...)` when returning the median so both odd and even cases return a `float`.

---

## 2. Problem Reframing
- **In plain English:** Design a data structure that accepts integers one by one in arbitrary order and can immediately report the median of all numbers seen so far — the single middle value when the count is odd, or the average of the two middle values when the count is even.
- **Input → Output:** A sequence of `addNum(num)` calls (returns `None`) interleaved with `findMedian()` calls (returns `float`). Guaranteed that `findMedian()` is only called after at least one number has been inserted.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "stream of integers" with interleaved `addNum` and `findMedian` | Online queries: you cannot wait until all inputs arrive to sort once. |
| Up to `5 * 10^4` total calls (`-10^5 <= num <= 10^5`) | Re-sorting (`O(n log n)` per query) or array-shifting (`O(n)` per insert) yields `O(n^2)` and risks TLE; need `O(log n)` insert and `O(1)` query. |
| Only the middle 1 or 2 elements are ever queried | You do not need full sorted order — only a partition into a smaller half and a larger half with `O(1)` access to their inner boundary. |

**What this rules out:**
- **Single heap:** A single min-heap or max-heap only gives `O(1)` access to an extreme end, never the midpoint; reaching the median requires popping `n / 2` elements (`O(n log n)`).
- **Sorted Python `list` (`bisect` + `insert`):** Binary search finds the position in `O(log n)`, but `list.insert()` shifts `O(n)` elements in memory, making `n` inserts `O(n^2)`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Append every number to a list in `O(1)` and call `sort()` inside `findMedian()`, or try to maintain two heaps by pushing directly into `lower` when `num <= -lower[0]` without carefully enforcing both ordering and size invariants.
- **Counterexample / Bottleneck:**
  - **Sort-on-query bottleneck:** With `25,000` insertions interleaved with `25,000` `findMedian()` calls, sorting each time does `sum_{i=1}^{25000} i log i ≈ 4 * 10^9` operations — far too slow.
  - **Value-ordering bug with two heaps:** If you simply alternate pushing into `lower` and `upper` to keep sizes balanced on `[5, 1]`, `lower` gets `{5}` and `upper` gets `{1}`. Now `max(lower) = 5 > min(upper) = 1`, violating the partition invariant; adding `3` next would misplace the median completely.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Imagine the sorted stream split right down the middle:
  ```text
  [ ... smaller half ... | max(lower) ]   <=   [ min(upper) | ... larger half ... ]
        max-heap: lower                               min-heap: upper
  ```
  You never care about the internal order inside either half — only that every value in `lower` is `<=` every value in `upper`, and that the two halves stay equal in size (or `lower` holds one extra element when `n` is odd).
- **State / Invariant:** After every `addNum(num)`:
  1. **Order invariant:** `max(lower) <= min(upper)` (whenever both are non-empty).
  2. **Size invariant:** `len(lower) == len(upper)` (even `n`) or `len(lower) == len(upper) + 1` (odd `n`).
- **Transition / Progression:** The clean 3-step "sieve" insert enforces both invariants automatically without casework:
  1. Push `num` into `lower` (negated).
  2. Immediately pop the largest element from `lower` and move it to `upper` — this guarantees the new value is compared against `lower`'s maximum, so `max(lower) <= min(upper)` always holds!
  3. If `upper` is now strictly larger than `lower`, pop the smallest element from `upper` and move it back to `lower` to restore `len(lower) >= len(upper)`.

---

## 6. Visual Dry Run
Trace on **Example 1** (`addNum(1)`, `addNum(2)`, `findMedian()`, `addNum(3)`, `findMedian()`), followed by an extra `addNum(0)` to show how a small incoming value settles cleanly.

```text
Operation     | Step 1: push lower | Step 2: max(lower)->upper | Step 3: rebalance if |upper|>|lower| | Output
--------------+--------------------+---------------------------+--------------------------------------+--------
addNum(1)     | lower: [1]         | lower: [], upper: [1]     | move 1->lower: lower:[1], upper:[]   | None
addNum(2)     | lower: [2, 1]      | lower: [1], upper: [2]    | sizes (1,1) ok                       | None
findMedian()  | (even: 1 == 1)     | (-lower[0] + upper[0])/2  | (1 + 2) / 2                          | 1.5
addNum(3)     | lower: [3, 1]      | lower: [1], upper: [2, 3] | move 2->lower: lower:[2,1], upper:[3]| None
findMedian()  | (odd: 2 > 1)       | -lower[0]                 | 2.0                                  | 2.0
addNum(0)*    | lower: [2, 1, 0]   | lower: [1,0], upper:[2,3] | sizes (2,2) ok -> median is (1+2)/2  | (1.5)
```
*(Values shown un-negated in `lower` with max first for readability; in Python `lower` stores their negatives. Notice on `addNum(0)*` how `2` is pushed across to `upper`, keeping `max(lower)=1 <= min(upper)=2` automatically.)*

---

## 7. Implementation Blueprint
1. **Initialize (`__init__`):** Create two empty lists: `self.lower` (max-heap via negated integers) and `self.upper` (min-heap).
2. **Insert (`addNum(num)`):**
   - Push `-num` into `self.lower`.
   - Pop the root from `self.lower`, negate it back to positive, and push it into `self.upper`.
   - If `len(self.upper) > len(self.lower)`, pop the root from `self.upper`, negate it, and push it into `self.lower`.
3. **Query (`findMedian()`):**
   - If `len(self.lower) > len(self.upper)`, return `float(-self.lower[0])`.
   - Otherwise both heaps have equal size; return `(-self.lower[0] + self.upper[0]) / 2`.
4. **Finalize:** No cleanup needed; every operation preserves both invariants for future calls.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single element (`n == 1`): After `addNum(x)`, `lower` holds `[-x]` and `upper` is empty; `findMedian()` only reads `lower[0]` and never indexes into the empty `upper`.
  - Negative numbers (down to `-10^5`) and duplicates (e.g., `[2, 2, 2]`): Negation works seamlessly on negative values (`-(-5) == 5`), and duplicates are split cleanly across both heaps without breaking `max(lower) <= min(upper)`.
- **Implementation traps:**
  - **Forgetting to negate on pop/peek:** Pushing `-num` into `lower` but forgetting the minus sign when moving to `upper` or computing the average corrupts the data silently.
  - **Skipping Step 2 when `upper` is empty:** Doing a conditional push directly into `lower` or `upper` without transferring across is error-prone when `upper` is empty or when `num` belongs on the opposite side; the 3-step sieve handles all cases uniformly.
  - **Follow-up intuition (bounded range `[0, 100]`):** Use a 101-bucket frequency array and walk counts in `O(1)` (`<= 101` steps) to find the median. If 99% are in `[0, 100]`, track counts of `< 0` and `> 100` (plus a small overflow structure if the median ever falls outside `[0, 100]`).

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `480. Sliding Window Median` | Not in repo | Direct extension of Two Heaps that adds element removal as a window slides, requiring lazy deletion. |
| `703. Kth Largest Element in a Stream` | `run 703` | Simpler streaming order statistic where the rank `k` is fixed, so a single min-heap suffices instead of two heaps. |
| `4. Median of Two Sorted Arrays` | `run 4` | Static (offline) median problem solved in `O(log(min(m, n)))` via binary search on the partition cut rather than heaps. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. What are the two invariants maintained between `lower` (max-heap) and `upper` (min-heap) after every `addNum` call?
2. Why does `addNum` always push into `lower` and immediately transfer `max(lower)` to `upper`, even when `num` turns out to be smaller than everything in `upper`?
3. How would you optimize `findMedian` to `O(1)` time and `O(1)` space if all incoming integers were guaranteed to lie in `[0, 100]`?

</details>
