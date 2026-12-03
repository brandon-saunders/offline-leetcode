# Preface: 215. Kth Largest Element in an Array

> **Topic:** `heap-and-priority-queue` · **Difficulty:** Medium · **Core Pattern:** Bounded Min-Heap of Size `k`

---

## 1. Prerequisites & Core Concepts
### Binary Min-Heap (Priority Queue)
- **What it is:** A complete binary tree stored compactly in an array where every parent is less than or equal to its children, guaranteeing the global minimum always sits at index `0`.
- **How it works:** Inserting appends to the end and "sifts up" along parent indices (`(i - 1) // 2`); popping replaces the root with the last element and "sifts down" toward the smaller child. Neither operation ever needs to sort the remaining elements.
- **Key operations & costs:**
  - Peek minimum (`heap[0]`): `O(1)`
  - Insert (`heappush`): `O(log h)` where `h` is the current heap size
  - Pop minimum (`heappop`): `O(log h)`
  - Build heap from list (`heapify`): `O(h)`
- **Python toolkit:**
```python
from heapq import heappush, heappop
```
  - Python's `heapq` module operates in place on a standard `list` and implements a **min-heap** only.
  - `heap[0]` reads the smallest element without mutating the heap; `heappop(heap)` removes and returns it.
  - Because this problem uses a min-heap directly (no negation needed), raw integers can be pushed and popped as-is.

*(Bonus note: an alternative `O(n)` average-time, `O(1)` extra-space approach uses **Quickselect** with `import random` and 3-way Dutch National Flag partitioning; the bounded min-heap is the cleanest guaranteed `O(n log k)` baseline.)*

---

## 2. Problem Reframing
- **In plain English:** Given an unsorted array of integers `nums` and a rank `k`, find the value that would land at the `k`th position from the top if the array were sorted in descending order. Duplicate values each occupy their own slot rather than collapsing into distinct values.
- **Input → Output:** An integer list `nums` (`1 <= len(nums) <= 10^5`) and an integer `k` (`1 <= k <= len(nums)`) → a single integer equal to the `k`th largest element (always exists because `1 <= k <= len(nums)`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Return the `k`th largest value ... without sorting the whole array" | Classic Top-`k` / order-statistic selection; avoid full `O(n log n)` sorting. |
| `1 <= k <= len(nums) <= 10^5` | An `O(n log k)` or `O(n)` solution easily passes; `O(n^2)` selection (e.g., repeated linear scans for the max) will time out when `k` is near `n / 2`. |
| Duplicates count separately ("rank in sorted order, not distinct") | Do not deduplicate with a `set`; keep every occurrence in the heap. |
| Only the `k`th element is needed, not the sorted order of all `n` elements | Maintaining a running "top-`k` VIP list" discards the `n - k` smaller values immediately. |

**What this rules out:**
- **Hash set deduplication:** Collapsing duplicates shifts ranks whenever repeated values exist (e.g., `[3, 2, 3, 1, 2, 4, 5, 5, 6], k = 4` has answer `4`, not `3`).
- **Sorting (`O(n log n)`):** Correct, but sorts all `n - k` irrelevant elements and ignores the follow-up hint to beat full sorting when `k << n`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either sort the entire array (`O(n log n)` time, `O(n)` space), or — when reaching for a heap — try to maintain a **max-heap** of size `k` because the prompt asks for the `k`th *largest*.
- **Counterexample / Bottleneck:**
  - **Max-heap of size `k` fails logically:** Popping from a max-heap evicts the *largest* element instead of the weakest candidate! On `nums = [3, 2, 1, 5, 6, 4], k = 2`, a size-2 max-heap pushes `3`, `2`, `1` → evicts `3` (keeps `{2, 1}`), pushes `5` → evicts `5`, pushes `6` → evicts `6`, pushes `4` → evicts `4`, ending with `{2, 1}` and returning `2` instead of `5`.
  - **Max-heap of all `n` elements** (`heapify` + `k` pops) works in `O(n + k log n)` time but uses `O(n)` space instead of `O(k)`, and cannot handle a stream without storing everything.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** To find the `k`th largest element, you want to keep the **`k` largest elements seen so far** and throw away everything smaller. The element you need to evict whenever a `k + 1`th candidate arrives is the **smallest** member of that top-`k` group — which is the exact root of a **min-heap**.
- **State / Invariant:** After processing each prefix of `nums`, the min-heap `largest` holds the `min(seen, k)` largest elements encountered so far. Once `len(largest) == k`, the root `largest[0]` is the smallest of the top `k` — i.e., the current `k`th largest value.
- **Transition / Progression:** Each incoming `value` is inserted into `largest`. If `len(largest)` exceeds `k`, `heappop` ejects the smallest of the `k + 1` values, restoring size `k` and guaranteeing that no evicted element can ever be in the final top `k`.

---

## 6. Visual Dry Run
Trace on **Example 1**: `nums = [3, 2, 1, 5, 6, 4]`, `k = 2`.

```text
Step | Incoming | After heappush | Size > 2? | Action        | Heap (min at root) | Current 2nd Largest
-----+----------+----------------+-----------+---------------+--------------------+--------------------
  1  |    3     | [3]            | No        | keep          | [3]                | (filling)
  2  |    2     | [2, 3]         | No        | keep          | [2, 3]             | 2
  3  |    1     | [1, 3, 2]      | Yes (3)   | pop min -> 1  | [2, 3]             | 2
  4  |    5     | [2, 3, 5]      | Yes (3)   | pop min -> 2  | [3, 5]             | 3
  5  |    6     | [3, 5, 6]      | Yes (3)   | pop min -> 3  | [5, 6]             | 5
  6  |    4     | [4, 6, 5]      | Yes (3)   | pop min -> 4  | [5, 6]             | 5  <-- key: 4 loses to 5 & 6
```

At the end, the heap holds the 2 largest numbers `{5, 6}` and `largest[0] == 5` is the `2`nd largest value.

---

## 7. Implementation Blueprint
1. **Initialize:** Create an empty list `largest` to serve as the min-heap.
2. **Main loop:** Iterate through every `value` in `nums`.
3. **Update / Transition:**
   - Push `value` onto `largest`.
   - If the heap now has strictly more than `k` elements, pop the minimum element to evict the weakest candidate.
4. **Finalize:** Return the root of `largest` (`largest[0]`), which is the smallest of the `k` largest elements.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `k == 1`: Heap stays size `1` after each eviction and tracks the global maximum.
  - `k == len(nums)`: No element is ever popped; the root is the global minimum.
  - All elements equal (e.g., `[5, 5, 5], k = 2`) or all negative (`-10^4 <= nums[i] <= 10^4`): Works identically without special cases.
- **Implementation traps:**
  - **Using a max-heap by mistake:** Negating values and bounding size to `k` evicts the largest elements and yields the `k`th *smallest* instead.
  - **Evicting before checking `len > k`:** Only pop once `len(largest) > k`, not `>= k`; otherwise the heap only keeps `k - 1` elements.
  - **Quickselect duplicate blowup (if implementing the bonus):** Standard 2-way Lomuto/Hoare partition degrades to `O(n^2)` on arrays full of duplicates unless you use 3-way Dutch National Flag partitioning (`<`, `==`, `>`).

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `703. Kth Largest Element in a Stream` | `run 703` | Exact same bounded min-heap of size `k`, adapted for online queries after every insertion. |
| `973. K Closest Points to Origin` | `run 973` | Top-`k` selection in reverse: finds the `k` *smallest* distances using a bounded max-heap (negated distance). |
| `347. Top K Frequent Elements` | `run 347` | Counts frequencies first, then selects the top `k` keys by count using a size-`k` min-heap (or bucket sort). |
| `75. Sort Colors` | Not in repo | Practices the exact 3-way Dutch National Flag partitioning used in the `O(n)` average Quickselect bonus. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why do we use a **min-heap** (and not a max-heap) of size `k` when searching for the `k`th **largest** element?
2. What is the exact time and space complexity of the bounded min-heap approach, and when does it significantly beat `O(n log n)` sorting?
3. If you switch to the Quickselect bonus solution, why is 3-way partitioning important when `nums` contains many duplicate values?

</details>
