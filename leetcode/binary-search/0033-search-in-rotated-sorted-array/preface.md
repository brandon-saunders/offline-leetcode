# Preface: 33. Search in Rotated Sorted Array

> **Topic:** `binary-search` · **Difficulty:** Medium · **Core Pattern:** Modified Binary Search (Sorted-Half Identification)

---

## 1. Prerequisites & Core Concepts
### Binary Search on a Piecewise-Sorted Array
- **What it is:** A standard inclusive `[left, right]` binary search adapted for an array split into two sorted ascending segments joined at a single rotation drop.
- **How it works:** Cutting the array at `mid` can only place the single rotation drop on one side of `mid` (or nowhere). Therefore, at least one of `[left..mid]` or `[mid..right]` is guaranteed to be strictly sorted. We can test in `O(1)` whether `target` falls inside that sorted half's endpoints, and discard half the search space every iteration.
- **Key operations & costs:**
  - Midpoint check & sorted-half test (`nums[left] <= nums[mid]`): `O(1)`
  - Range check against endpoints: `O(1)`
  - Overall: `O(log n)` time, `O(1)` extra space
- **Python toolkit:** This problem uses only Python built-ins—no standard library imports are needed:
  - `(left + right) // 2`: integer midpoint calculation (Python integers do not overflow).
  - Chained comparisons (`nums[left] <= target < nums[mid]` and `nums[mid] < target <= nums[right]`): concisely and safely express strict/inclusive range membership without repeating `target`.

---

## 2. Problem Reframing
- **In plain English:** Take a strictly increasing array of unique integers, cut it at some unknown point, and swap the two pieces (or leave it unrotated). Find the index of `target` in logarithmic time.
- **Input → Output:** Given a possibly rotated sorted array `nums` of distinct integers and an integer `target`, return the 0-based index where `nums[i] == target`, or `-1` if `target` is absent.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "sorted in increasing order, then possibly rotated" | The global monotonic property is broken at most once; locally, at least one side of any midpoint remains completely sorted. |
| "Your algorithm must take `O(log n)` time" with `1 <= len(nums) <= 5000` | Rules out a linear scan (`O(n)`) and forces a halving binary search strategy. |
| "All elements are distinct" | Eliminates ambiguous ties like `nums[left] == nums[mid] == nums[right]`, guaranteeing `nums[left] <= nums[mid]` unambiguously identifies a sorted left half. |

**What this rules out:**
- **Linear scan (`O(n)`):** Passes small constraints in practice, but violates the explicit `O(log n)` requirement.
- **Sort-then-search (`O(n log n)`):** Too slow and destroys original indices.
- **Duplicate-shrinking fallback (as in LC 81):** Unnecessary here because distinctness ensures a strict `O(log n)` worst case.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Compare `target` directly against `nums[mid]` as in classic binary search (`if target < nums[mid]: right = mid - 1`), or try to scan linearly to locate the rotation pivot first.
- **Counterexample / Bottleneck:**
  - **Classic comparison fails:** On `nums = [4, 5, 6, 7, 0, 1, 2]` with `target = 0`, `mid = 3` (`nums[3] = 7`). Since `target (0) < nums[mid] (7)`, classic binary search goes left into `[4, 5, 6]`, discarding `0` completely.
  - **Linear pivot scan fails complexity:** Finding the drop by scanning `nums[i] > nums[i + 1]` takes `O(n)` time when the drop is near the end, violating `O(log n)`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** You do not need the *entire* array to be sorted to decide which half to discard—you only need *one* half around `mid` to be sorted so you can definitively answer "could `target` live inside this half?"
- **State / Invariant:**
  - `left` and `right` form an inclusive window `[left, right]` that contains `target` if `target` exists in `nums` at all.
  - After checking `nums[mid] == target`, comparing `nums[left] <= nums[mid]` partitions the geometry into two mutually exclusive cases:
    1. `nums[left] <= nums[mid]` → `[left..mid]` contains no rotation drop and is monotonically increasing (note `<=` handles the 2-element case where `left == mid`).
    2. `nums[left] > nums[mid]` → the rotation drop lies in `[left..mid]`, so `[mid..right]` is guaranteed to be monotonically increasing.
- **Transition / Progression:** Once the sorted half is identified, check whether `target` lies within its value bounds (excluding `mid`, which was already checked):
  - If yes, shrink the window to that sorted half (`right = mid - 1` or `left = mid + 1`).
  - If no, `target` cannot be in the sorted half, so discard it and move to the other half.

---

## 6. Visual Dry Run
Input: `nums = [4, 5, 6, 7, 0, 1, 2]`, `target = 0` (Example 1)

```text
Index:   0  1  2  3  4  5  6
Value:  [4, 5, 6, 7, 0, 1, 2]

Step 1: left = 0, right = 6 -> mid = 3 (nums[3] = 7 != 0)
  nums[left] (4) <= nums[mid] (7) -> Left half [4, 5, 6, 7] is sorted.
  Is 4 <= target (0) < 7? NO -> target cannot be in [0..3].
  Action: left = mid + 1 = 4

Step 2: left = 4, right = 6 -> mid = 5 (nums[5] = 1 != 0)
  nums[left] (0) <= nums[mid] (1) -> Left half [0, 1] is sorted.
  Is 0 <= target (0) < 1? YES -> target must be in [4..4].
  Action: right = mid - 1 = 4

Step 3: left = 4, right = 4 -> mid = 4 (nums[4] = 0 == target)
  Action: FOUND -> return 4
```

---

## 7. Implementation Blueprint
1. **Initialize:** Set inclusive bounds `left = 0` and `right = len(nums) - 1`.
2. **Main loop:** While `left <= right`, compute `mid = (left + right) // 2`. If `nums[mid] == target`, return `mid` immediately.
3. **Update / Transition:**
   - Check if `nums[left] <= nums[mid]` (left half is sorted):
     - If `nums[left] <= target < nums[mid]`, narrow to the left half (`right = mid - 1`).
     - Otherwise, narrow to the right half (`left = mid + 1`).
   - Else (right half is sorted):
     - If `nums[mid] < target <= nums[right]`, narrow to the right half (`left = mid + 1`).
     - Otherwise, narrow to the left half (`right = mid - 1`).
4. **Finalize:** If the loop exits (`left > right`), `target` is absent; return `-1`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single-element array (`[1]`, `target = 0` or `target = 1`): `left == mid == right == 0`; the `nums[mid] == target` check handles matches immediately, and the bounds update exits on the next iteration.
  - Unrotated array (`[1, 2, 3, 4, 5]`): `nums[left] <= nums[mid]` is always true, smoothly degenerating to standard binary search.
  - Two-element rotated array (`[3, 1]`, `target = 1`): `left = 0, right = 1, mid = 0` gives `left == mid`, so `nums[left] == nums[mid]`.
- **Implementation traps:**
  - **Using strict `<` in `nums[left] < nums[mid]`:** Breaks on 2-element windows (`[3, 1]`, `target = 1`) where `mid == left`: it wrongly enters the "right half is sorted" branch and tests `nums[0] < target <= nums[1]` (`3 < 1 <= 1`, False), then sets `right = -1` and misses `1`. Always use `<=`.
  - **Forgetting `<=` on outer endpoints (`nums[left] <= target` or `target <= nums[right]`):** Misses `target` when it sits directly at `left` or `right`.
  - **Using `while left < right` without a post-loop check:** Skips checking the final single-element window when `left == right`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `81. Search in Rotated Sorted Array II` | Not in repo | Direct follow-up allowing duplicates; adds an ambiguous `nums[left] == nums[mid] == nums[right]` case that degrades worst-case time to `O(n)`. |
| `153. Find Minimum in Rotated Sorted Array` | `run 153` | Uses the same rotated-array structure to find the pivot minimum directly, requiring only a `nums[mid]` vs. `nums[right]` comparison. |
| `704. Binary Search` | `run 704` | Classic unrotated binary search; serves as the baseline before adding sorted-half identification. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is at least one of `[left..mid]` or `[mid..right]` always sorted in a rotated array with distinct elements?
2. What breaks if you write `nums[left] < nums[mid]` instead of `nums[left] <= nums[mid]`? Give a 2-element counterexample.
3. Once you know `[left..mid]` is sorted and `nums[mid] != target`, what exact range check decides whether to keep the left half?

</details>
