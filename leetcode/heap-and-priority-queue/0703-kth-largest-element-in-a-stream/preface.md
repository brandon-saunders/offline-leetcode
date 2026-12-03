# Preface: 703. Kth Largest Element in a Stream

> **Topic:** `heap-and-priority-queue` · **Difficulty:** Easy · **Core Pattern:** Fixed-Size Min-Heap (Streaming Top-K)

---

## 1. Prerequisites & Core Concepts
### Fixed-Size Min-Heap (Priority Queue)
- **What it is:** A binary min-heap capped at `k` elements that retains *only* the `k` largest values seen in a data stream so far.
- **How it works:** It feels backwards at first—why use a **min**-heap to find the `k`th **largest**? Because among the `k` largest elements, the `k`th largest is the **smallest** of that elite group! Putting them in a min-heap exposes the `k`th largest directly at the root (`heap[0]`) in `O(1)` time, and whenever a new value pushes the heap to `k + 1` elements, popping the minimum immediately evicts the one element that no longer belongs in the top `k`.
- **Key operations & costs:**
  - `heappush(heap, val)`: Insert a new stream value in `O(log k)`.
  - `heappop(heap)`: Evict the smallest element when `len(heap) > k` in `O(log k)`.
  - `heap[0]`: Peek at the `k`th largest element in `O(1)`.
  - Memory footprint: `O(k)`—independent of how long the stream grows.
- **Python toolkit:**
```python
from heapq import heappop, heappush
```
  - `heapq` operates in place on a standard Python `list`, maintaining the min-heap invariant (`heap[0]` is always the minimum).
  - `heappush` followed by a conditional `heappop` whenever `len(heap) > k` keeps the heap cleanly bounded to `k` elements across both initialization and streaming inserts.

---

## 2. Problem Reframing
- **In plain English:** Design a data structure initialized with an integer `k` and an initial list of scores. Every time a new score arrives via `add(val)`, insert it into the running collection and immediately report the `k`th highest score seen so far (duplicates count as separate ranks).
- **Input → Output:**
  - `KthLargest(k: int, nums: list[int])` initializes state (`nums` may have fewer than `k` elements, including `0`).
  - `add(val: int) -> int` inserts `val` and returns the `k`th largest value across all elements seen so far. Every `add` call is guaranteed to leave at least `k` values in the stream.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Track the `k`th largest value in an integer stream" | Online/streaming top-`k` query—we only ever need the top `k` elements, never the `m - k` smaller ones. |
| "Values are only added (never deleted)" | Once an element falls below the top `k`, it can **never** re-enter the top `k`, so discarding it permanently is safe! |
| `0 <= len(nums) <= 10^4`, up to `10^4` calls to `add` | Re-sorting on every `add` is `O(m log m)` per call (`~10^9` total work, too slow); `O(log k)` per `add` easily finishes in milliseconds. |
| "Counting equal values separately" | Duplicates stay as separate heap entries—do **not** use a `set` or deduplicate values. |

**What this rules out:**
- **Quickselect:** Great for a one-shot static array (`O(n)` average), but unusable efficiently for an online stream with `10^4` incremental `add` queries.
- **Max-Heap of All Elements:** Finding the `k`th largest in a max-heap requires popping `k` items and pushing them back (`O(k log m)` per `add`) plus `O(m)` space to store the whole stream.
- **Re-sorting a List on Every `add`:** Costs `O(m log m)` per insertion and stores all `m` historical values.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (1 — Sort on every `add`):** Append `val` to `self.nums`, call `self.nums.sort()`, and return `self.nums[-k]`.
- **Bottleneck:** With `10^4` initial elements and `10^4` calls to `add`, the list reaches size `m = 20,000`. Sorting on every call takes `O(m log m)` per `add`, totaling roughly `10^4 × 20,000 × 14 ≈ 2.8 × 10^9` operations—far slower than `O(log k)` per call.
- **First instinct (2 — Using a max-heap instead of a min-heap):** Because the prompt asks for the `k`th *largest*, it is tempting to maintain a max-heap of size `k`.
- **Counterexample:** Suppose `k = 3`, `nums = [4, 5, 8]`, and `add(10)` arrives. In a max-heap `[8, 5, 4]`, popping the root evicts `8` (the *largest* value!) instead of `4` (the smallest of the top `k`), leaving `[10, 5, 4]` and losing `8` forever. You need a **min-heap** so the eviction end is the *smallest* member of the top `k`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Since elements are only inserted and never removed, the `k`th largest value can only stay the same or increase over time. Any element that is not among the `k` largest right now can never become one of the `k` largest later—so we can throw it away forever.
- **State / Invariant:**
  - After `__init__`, `self.heap` is a min-heap containing the `min(len(nums), k)` largest elements seen so far.
  - After every `add(val)` call, `len(self.heap) == k` and `self.heap` holds the exact `k` largest elements in the entire stream.
  - Therefore, `self.heap[0]` (the minimum of the `k` largest) is **always** the `k`th largest element in the stream.
- **Transition / Progression:**
  - When a new `val` arrives, push it into `self.heap`.
  - If `len(self.heap) > k`, pop the minimum:
    - If `val` was smaller than the previous `k`th largest, `val` itself rises to the root and gets popped right back out, leaving the top `k` unchanged.
    - If `val` was larger than the previous `k`th largest, the old `k`th largest gets popped out and the new root becomes the updated `k`th largest.

---

## 6. Visual Dry Run
**Example 1:** `k = 3`, `nums = [4, 5, 8, 2]`, followed by `add(3), add(5), add(10), add(9), add(4)`

```text
__init__(k=3, nums=[4, 5, 8, 2]):
  push 4 -> heap = [4]           (size 1 <= 3)
  push 5 -> heap = [4, 5]        (size 2 <= 3)
  push 8 -> heap = [4, 5, 8]     (size 3 <= 3)
  push 2 -> heap = [2, 4, 8, 5]  (size 4 > 3 -> pop 2) -> heap = [4, 5, 8]

Streaming add() calls:
Op      | Push -> Temp Heap     | Size > 3? | Evicted | Final Min-Heap | Return heap[0]
--------+-----------------------+-----------+---------+----------------+---------------
add(3)  | [3, 4, 8, 5]          | Yes       |    3    | [4, 5, 8]      | 4
add(5)  | [4, 5, 8, 5]          | Yes       |    4    | [5, 5, 8]      | 5
add(10) | [5, 5, 8, 10]         | Yes       |    5    | [5, 8, 10]     | 5
add(9)  | [5, 8, 10, 9]         | Yes       |    5    | [8, 9, 10]     | 8
add(4)  | [4, 8, 10, 9]         | Yes       |    4    | [8, 9, 10]     | 8
```

*Key decision on `add(5)` and `add(10)`:* When `5` arrives, duplicate `5`s stay separately in `[5, 5, 8]`, so `heap[0]` is `5`. When `10` arrives, only *one* copy of `5` is evicted, leaving `[5, 8, 10]`, so the 3rd largest is still `5`!

---

## 7. Implementation Blueprint
1. **Initialize (`__init__`):** Store `self.k = k` and an empty list `self.heap = []`. Loop through each `val` in `nums`, pushing it onto `self.heap` and popping whenever `len(self.heap) > k`.
2. **Insert (`add`):** Push `val` onto `self.heap`.
3. **Maintain invariant:** If `len(self.heap) > self.k`, pop the smallest element with `heappop(self.heap)`.
4. **Finalize (`add`):** Return `self.heap[0]`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `nums` has fewer than `k` elements (e.g., `k = 1, nums = []` or `k = 3, nums = [5, 10]`): `__init__` must **not** assume `len(nums) >= k` or index `self.heap[0]`. On the first `add`, `len(self.heap)` reaches `k`, so the `if len(self.heap) > self.k` guard skips popping and `self.heap[0]` is valid.
  - Duplicate values (Example 2: `k = 4, nums = [7, 7, 7, 7, 8, 3]`): Duplicates must all be kept in the heap; never skip pushing `val` just because `val == self.heap[0]`.
  - Negative values (`-10^4 <= val <= 10^4`): Min-heap handles negatives naturally without special sentinels.
- **Implementation traps:**
  - **Evicting unconditionally in `add`:** If `len(nums) == k - 1`, the very first `add` brings the heap to size `k` (not `k + 1`). Always guard `heappop` with `if len(self.heap) > self.k:`.
  - **Using `heap[0]` vs `heap[-1]`:** In a binary min-heap, `heap[0]` is guaranteed to be the minimum, whereas `heap[-1]` is *not* guaranteed to be the maximum (only a leaf).
  - **Assuming `self.heap` is fully sorted:** A heap only guarantees the parent-child heap property, not full sorted order; only `self.heap[0]` is guaranteed to be the `k`th largest.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `215. Kth Largest Element in an Array` | `run 215` | Static offline version of the exact same problem—can use the same size-`k` min-heap (`O(n log k)`) or Quickselect (`O(n)` average). |
| `973. K Closest Points to Origin` | `run 973` | Mirror image of the fixed-size heap trick: uses a size-`k` **max**-heap to keep the `k` *smallest* distances by evicting the farthest point. |
| `295. Find Median from Data Stream` | `run 295` | Generalizes streaming rank queries from a fixed `k` to a moving rank (`n / 2`), requiring **two** balanced heaps (a max-heap for the lower half and a min-heap for the upper half). |
| `347. Top K Frequent Elements` | `run 347` | Combines frequency counting with a size-`k` min-heap (or bucket sort) to retain the `k` most frequent items. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why do we use a **min**-heap of size `k`—rather than a max-heap—to track the `k`th **largest** element?
2. Why is it safe to permanently discard every element evicted from the size-`k` min-heap?
3. What bug occurs if `add(val)` always calls `heappushpop` (or unconditionally pops) when `len(nums) == k - 1`?

</details>
