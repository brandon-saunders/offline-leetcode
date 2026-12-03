# Preface: 347. Top K Frequent Elements

> **Topic:** `arrays-and-hashing` · **Difficulty:** Medium · **Core Pattern:** Frequency Hash Map + Bucket Sort

---

## 1. Prerequisites & Core Concepts

### Hash Map Frequency Counting
- **What it is:** A dictionary mapping each distinct value in an array to the exact number of times it appears.
- **How it works:** One linear pass increments each key's count in `O(1)` average time, collapsing duplicate elements into `(value, frequency)` pairs.
- **Key operations & costs:**
  - Build frequency table over `n` elements: `O(n)` time, `O(u)` space (`u <= n` distinct values).
  - Iterate over `(value, freq)` pairs: `O(u)` time.
- **Python toolkit:**
```python
from collections import Counter
```
  - `Counter(nums)` builds the complete `{value: frequency}` map in C-speed `O(n)` time.
  - `.items()` yields `(num, freq)` pairs cleanly for bucketing. (Note: `counts.most_common(k)` exists in Python and uses a heap internally in `O(n log k)`, so avoid relying on it if you want to practice the true `O(n)` bucket-sort solution.)

### Bucket Sort on Bounded Integer Keys
- **What it is:** A non-comparison sorting technique that places items directly into an array of buckets indexed by their integer key, eliminating the `O(n log n)` comparison lower bound.
- **How it works:** When the key you are sorting by—here, an element's *frequency*—is guaranteed to be an integer in `[1, n]`, an array `buckets` of length `n + 1` lets you drop every element directly into `buckets[freq]` in `O(1)` time. Reading buckets from index `n` down to `1` visits elements in exact descending frequency order.
- **Key operations & costs:**
  - Allocate `n + 1` empty buckets: `O(n)` time and space.
  - Insert `u` distinct elements into `buckets[freq]`: `O(u) <= O(n)` time.
  - Descending scan across buckets until `k` elements are collected: `O(n)` total time (even with a nested loop, the inner loop runs at most `u <= n` times combined across all buckets).

---

## 2. Problem Reframing
- **In plain English:** Given an integer array `nums` and an integer `k`, return the `k` distinct numbers that appear most often in `nums`, in any order, in strictly better than `O(n log n)` time.
- **Input → Output:**
  - Input: `nums: list[int]` (`1 <= len(nums) <= 10^5`), `k: int` (`1 <= k <=` number of distinct values).
  - Output: `list[int]` of length `k` containing the `k` most frequent distinct values (the problem guarantees this set is unique, so no tie-breaking rule is needed at the `k`-th boundary).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "top `k` ... highest occurrence counts" | First compress `nums` into `(value, frequency)` pairs with a hash map (`Counter`). |
| "better than `O(n log n)`" + `1 <= len(nums) <= 10^5` | Sorting all distinct items by frequency (`O(n log n)`) fails the follow-up; aim for `O(n log k)` (min-heap) or true `O(n)` (bucket sort). |
| "Output order does not matter" + "answer is guaranteed to be unique" | No need to sort ties within the same frequency bucket or maintain a specific output order. |
| Frequency is bounded by `[1, len(nums)]` | Even though `nums[i]` ranges over `[-10^4, 10^4]`, the *count* of any value can never exceed `n`, making frequency an ideal array index for bucket sort. |

**What this rules out:**
- **Full comparison sort on frequencies (`sorted(counts, ...)`):** Takes `O(u log u)` = `O(n log n)` worst case when all elements are distinct, failing the follow-up.
- **Bucket sorting by element *value*:** Values can be negative and span `[-10^4, 10^4]`; we want to rank by *frequency* (`1..n`), not value.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Count frequencies with a dictionary, sort all distinct keys by frequency descending, and slice `[:k]`.
- **Counterexample / Bottleneck:**
  - When `nums = [1, 2, 3, ..., 100000]` and `k = 50000`, every element is distinct (`u = n = 10^5`). Comparison-sorting the keys costs `O(n log n)`, violating the follow-up.
  - A **size-`k` min-heap** (`heapq`) improves this to `O(n log k)` (great when `k << n`), but when `k` is close to `n` (e.g., `k = n / 2`), `O(n log k)` still degrades to `O(n log n)`.
  - **Bucket sort** achieves deterministic `O(n)` time regardless of how large `k` is, because frequencies are always bounded by `n`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Flip the mapping! The hash map maps `value -> frequency`. Because every frequency is an integer in `1..n`, we can invert it into an **array indexed by frequency**: `frequency -> list of values with that frequency`. Array indices are already sorted from `0` to `n`, giving us free descending order with zero comparisons!
- **State / Invariant:**
  - `counts[x]` = exact occurrence count of `x` in `nums`.
  - `buckets[f]` = list of all distinct values `x` such that `counts[x] == f`, for `1 <= f <= len(nums)`.
  - Every distinct value from `nums` appears in **exactly one** bucket, so the sum of `len(buckets[f])` across all `f` equals `u <= n`.
- **Transition / Progression:**
  - Scan `freq` downward from `len(nums)` to `1`.
  - Because higher indices correspond to strictly higher frequencies, every element encountered before `result` reaches size `k` is guaranteed to belong to the top `k`. Stop immediately once `len(result) == k`.

---

## 6. Visual Dry Run
Input: `nums = [1, 1, 1, 2, 2, 3]`, `k = 2` (`n = 6`).

**Step 1 — Count frequencies:**
```text
counts = {1: 3, 2: 2, 3: 1}
```

**Step 2 — Place each distinct value into `buckets[freq]` (indices `0..6`):**
```text
freq:    0     1     2     3     4     5     6
buckets: []   [3]   [2]   [1]   []    []    []
```

**Step 3 — Scan `freq` from `6` down to `1`, stopping at `k = 2`:**
```text
freq | buckets[freq] | action                     | result
-----|---------------|----------------------------|--------
  6  | []            | skip                       | []
  5  | []            | skip                       | []
  4  | []            | skip                       | []
  3  | [1]           | append 1 (len=1 < 2)       | [1]
  2  | [2]           | append 2 (len=2 == k!)     | [1, 2] -> RETURN immediately
```

Key decision at `freq = 2`: as soon as `len(result) == k`, we return immediately without inspecting `freq = 1` (and even if `buckets[freq]` had multiple elements, checking `len(result) == k` inside the inner loop guarantees we never overshoot `k`).

---

## 7. Implementation Blueprint
1. **Initialize:** Compute the frequency map `counts = Counter(nums)`. Allocate `buckets` as a list of `len(nums) + 1` independent empty lists.
2. **Populate buckets:** For each `(num, freq)` pair in `counts.items()`, append `num` to `buckets[freq]`.
3. **Descending scan:** Create an empty list `result`. Loop `freq` from `len(nums)` down to `1`:
   - For each `num` in `buckets[freq]`:
     - Append `num` to `result`.
     - If `len(result) == k`, return `result` immediately.
4. **Finalize:** Return `result` (fallback after the loop).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - All elements identical (e.g., `nums = [7, 7, 7, 7], k = 1`): frequency equals `len(nums) = 4`, which requires `buckets` to have length `len(nums) + 1` (index `4` must exist!).
  - Single-element array (`nums = [1], k = 1`): `buckets` has length `2`; `1` lands in `buckets[1]`.
  - Negative values (`nums = [-5, -5, 0], k = 1`): works seamlessly because buckets are indexed by *frequency* (always positive `1..n`), never by the element value.
  - `k ==` number of distinct elements: returns all distinct values.
- **Implementation traps:**
  - **Bucket list aliasing:** Writing `buckets = [[]] * (len(nums) + 1)` makes every frequency share one list—always use `[[] for _ in range(len(nums) + 1)]`.
  - **Off-by-one bucket size:** Allocating `len(nums)` buckets instead of `len(nums) + 1` raises `IndexError` when all elements in `nums` are the same.
  - **Wrongly thinking nested loops are `O(n²)`:** Walking `n` buckets and their contents is `O(n + u) = O(n)` total because each distinct element lives in only one bucket.
  - **Forgetting to check `len(result) == k` inside the inner loop:** Checking only after a whole bucket finishes is safe here *only* because the top-`k` answer is guaranteed unique (no tie splits the `k`-th boundary), but checking inside the inner loop is cleaner and defensively prevents overshooting `k`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `215. Kth Largest Element in an Array` | `run 215` | Top-`k` selection by raw value rather than frequency; since values aren't bounded by `n`, it uses a size-`k` min-heap (`O(n log k)`) or Quickselect (`O(n)` average). |
| `973. K Closest Points to Origin` | `run 973` | Same top-`k` selection structure with a computed distance key instead of a bounded integer count, favoring a heap or Quickselect. |
| `895. Maximum Frequency Stack` | Not in repo | Uses the exact same frequency-indexed bucket idea (`freq -> stack of values`) so popping the most frequent element takes `O(1)` without sorting. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why can we bucket-sort by frequency in `O(n)` time here, even though `nums[i]` itself can be negative or large?
2. Why does `buckets` need `len(nums) + 1` slots instead of `len(nums)`, and why is the nested scan over `buckets` still `O(n)` rather than `O(n²)`?
3. When would you prefer the `O(n log k)` min-heap approach over bucket sort (for instance, in a streaming setting or when `k` is tiny)?

</details>
