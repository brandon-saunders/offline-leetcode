# Preface: 153. Find Minimum in Rotated Sorted Array

> **Topic:** `binary-search` · **Difficulty:** Medium · **Core Pattern:** Modified Binary Search (Rotation Pivot Boundary)

---

## 1. Prerequisites & Core Concepts
### Binary Search on a Monotonic Predicate
- **What it is:** A divide-and-conquer search over an index interval `[left, right]` that discards half of the remaining candidates on every probe by testing a yes/no condition that flips from `False` to `True` at a single boundary.
- **How it works:** Standard binary search looks for a target value in a sorted array, but the same machinery works whenever the array splits into two contiguous zones—a prefix where a predicate is `False` and a suffix where it is `True`. By maintaining `[left, right]` so the first `True` index always stays inside the window, the bounds converge on the exact boundary in `O(log n)` steps.
- **Key operations & costs:**
  - Compute midpoint `(left + right) // 2`: `O(1)`
  - Array random-access lookup `nums[i]`: `O(1)`
  - Halving the inclusive window `[left, right]`: `O(log n)` iterations, `O(1)` extra space
- **Python toolkit:** This problem uses only Python built-ins (`len`, integer indexing, and floor division `//`).
  - `mid = (left + right) // 2` always floors toward negative infinity, so whenever `left < right`, `left <= mid < right` is strictly guaranteed (preventing infinite loops when setting `right = mid`).
  - Python integers have arbitrary precision, so `left + right` cannot overflow.

---

## 2. Problem Reframing
- **In plain English:** A strictly increasing array of unique integers has been cyclically shifted to the right some number of times (possibly back to its original sorted order). Locate the smallest element without scanning the whole array.
- **Input → Output:** Given a non-empty list `nums` of distinct integers forming a rotated sorted array, return the **minimum value** (not its index). Because `len(nums) >= 1`, a minimum always exists.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "sorted in increasing order, then rotated" | The array consists of at most two ascending segments separated by a single downward "cliff" where the minimum sits. |
| "Return its minimum element in `O(log n)` time" | Explicitly forbids an `O(n)` linear scan; you must halve the candidate range each step via binary search. |
| `1 <= n <= 5000` and "All values are unique" | Strict inequalities (`<` or `>`) always hold between distinct indices, so comparing `nums[mid]` with an endpoint is never ambiguous. |
| "`n` rotations leave the array unchanged" | A fully sorted (unrotated) array is a valid input—your boundary logic must handle zero cliffs without special-case breakage. |

**What this rules out:**
- **Linear scan (`min(nums)`):** Correct in `O(n)` time, but violates the required `O(log n)` complexity.
- **Two pointers shrinking from both ends:** Moves by one index per step (`O(n)`), offering no asymptotic speedup over a scan.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Two classic missteps happen here:
  1. Scanning with `min(nums)`—fails the `O(log n)` constraint.
  2. Comparing `nums[mid]` against **`nums[left]`** instead of `nums[right]`, assuming `nums[mid] >= nums[left]` means "left half is sorted, so the minimum must be to the right."
- **Counterexample / Bottleneck:** Consider the unrotated array `nums = [1, 2, 3, 4, 5]`:
  - `left = 0`, `right = 4`, `mid = 2` (`nums[mid] = 3`).
  - Comparing with `nums[left] = 1` sees `3 >= 1` (left half is sorted) and mistakenly moves `left = mid + 1 = 3`, discarding the true minimum `1`!
  - A second common bug is writing `right = mid - 1` when `nums[mid] < nums[right]`. On `nums = [3, 4, 5, 1, 2]`, once `left = 3, right = 4, mid = 3`, `nums[3] = 1 < nums[4] = 2`; setting `right = mid - 1 = 2` throws away `1` itself.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Think of the rotated array as two sorted shelves—a higher left shelf and a lower right shelf (with the left shelf empty if unrotated). Every element on the left shelf is **strictly greater than** `nums[right]`, while every element on the right shelf is **less than or equal to** `nums[right]`. Thus, the predicate `nums[i] <= nums[right]` is `False` on the entire left shelf and `True` on the entire right shelf—and the minimum is simply the **first `True` index**.
- **State / Invariant:** Maintain an inclusive interval `[left, right]` that is guaranteed to contain the minimum element at the start and end of every iteration.
- **Transition / Progression:** Compare `nums[mid]` against `nums[right]` (the current window's right endpoint, which always lives on the right shelf of the active subarray):
  - If `nums[mid] > nums[right]`, `mid` is strictly on the higher left shelf. The minimum must lie strictly to its right, so `left = mid + 1` preserves the invariant and shrinks the window.
  - Otherwise (`nums[mid] < nums[right]`, since values are distinct and `mid < right`), `mid` is on the lower right shelf—so the minimum is either `mid` itself or to its left. Setting `right = mid` keeps `mid` inside the window while discarding everything strictly greater to its right.
  - Because `mid < right`, both branches strictly reduce `right - left`, guaranteeing termination when `left == right`.

---

## 6. Visual Dry Run
Trace on Example 1: `nums = [3, 4, 5, 1, 2]`

```text
Index:     0   1   2   3   4
Values:  [ 3,  4,  5,  1,  2 ]
           ^~~~~~~~^   ^~~~^
          left shelf   right shelf (<= nums[right])

Init:   left = 0, right = 4

Iter 1: mid = (0 + 4) // 2 = 2
        nums[mid] = 5, nums[right] = 2
        5 > 2  --> mid is on the left shelf; drop is strictly right
        Update: left = mid + 1 = 3
        Active window: indices [3..4] -> [1, 2]

Iter 2: mid = (3 + 4) // 2 = 3
        nums[mid] = 1, nums[right] = 2
        1 < 2  --> mid is on the right shelf; keep mid as candidate
        Update: right = mid = 3
        Active window: indices [3..3] -> [1]

Stop:   left == right == 3  --> return nums[3] = 1
```

Key decision in Iter 2: because `mid` itself might be the minimum, we set `right = mid` (not `mid - 1`), which lands directly on index `3`.

---

## 7. Implementation Blueprint
1. **Initialize:** Set `left = 0` and `right = len(nums) - 1` so the inclusive window `[left, right]` covers the whole array.
2. **Main loop:** Loop strictly while `left < right` (stopping once the window narrows to a single index).
3. **Update / Transition:**
   - Compute `mid = (left + right) // 2`.
   - If `nums[mid] > nums[right]`, discard the left half including `mid` by setting `left = mid + 1`.
   - Otherwise, discard the right half strictly past `mid` while keeping `mid` by setting `right = mid`.
4. **Finalize:** When the loop exits, `left == right` points to the unique minimum; return `nums[left]`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single-element array (`n = 1`, e.g. `[7]`): `left == right == 0`, loop skips cleanly and returns `nums[0]`.
  - Unrotated / `n`-rotated array (e.g. `[11, 13, 15, 17]`): `nums[mid] < nums[right]` on every step, shrinking `right` all the way down to `0` and returning `nums[0]`.
  - Two-element rotated array (e.g. `[2, 1]`): `mid = 0`, `nums[0] > nums[1]`, sets `left = 1` and returns `1`.
  - Minimum at the last index (e.g. `[2, 3, 4, 5, 1]`): `nums[mid] > nums[right]` repeatedly pushes `left` to `n - 1`.
- **Implementation traps:**
  - **Using `while left <= right` with `right = mid`:** When `left == right`, `mid == right` triggers `right = mid` forever (infinite loop). Always use `while left < right` for boundary-convergence binary search.
  - **Setting `right = mid - 1`:** Discards `mid` when `mid` is the minimum.
  - **Returning `left` instead of `nums[left]`:** The problem asks for the minimum *value*, not its index.
  - **Comparing against `nums[left]`:** Breaks whenever the current window `[left, right]` is already sorted without a cliff.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `154. Find Minimum in Rotated Sorted Array II` | Not in repo | Direct follow-up allowing duplicates; adds a third branch (`right -= 1`) when `nums[mid] == nums[right]`, degrading worst-case time to `O(n)`. |
| `33. Search in Rotated Sorted Array` | `run 33` | Searches for an arbitrary target instead of the minimum; identifies which half is sorted at each step to decide where `target` can live. |
| `81. Search in Rotated Sorted Array II` | Not in repo | Combines target search in a rotated array with duplicate handling, facing the same ambiguity when endpoints match `nums[mid]`. |
| `162. Find Peak Element` | Not in repo | Uses the exact same `while left < right` / `left = mid + 1` / `right = mid` convergence template, but branches on local slope `nums[mid] < nums[mid + 1]`. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why do we compare `nums[mid]` with `nums[right]` instead of `nums[left]`, and what simple input breaks a naive `nums[left]` comparison?
2. Why does the `else` branch update `right = mid` instead of `right = mid - 1`, and why does that not cause an infinite loop with `while left < right`?
3. How does the algorithm behave when the array was rotated `n` times (i.e., is completely sorted)?

</details>
