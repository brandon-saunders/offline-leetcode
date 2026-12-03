# Preface: 704. Binary Search

> **Topic:** `binary-search` · **Difficulty:** Easy · **Core Pattern:** Classic Exact-Match Binary Search

---

## 1. Prerequisites & Core Concepts
### Binary Search on a Sorted Array (Closed-Interval Form)
- **What it is:** A divide-and-conquer search algorithm for sorted sequences. By inspecting the middle element of the active search window, you immediately learn whether the target matches, lies strictly to the right, or lies strictly to the left — discarding half of the remaining candidates in a single comparison.
- **How it works:** Maintain two inclusive boundary indices `[left, right]` bounding all indices where `target` could still live. Each step computes `mid = (left + right) // 2` and either finds `target` immediately or shrinks `[left, right]` strictly past `mid` (`left = mid + 1` or `right = mid - 1`).
- **Key operations & costs:**
  - Index access `nums[mid]` and comparison: `O(1)`.
  - Search window size after `t` iterations: at most `n / 2^t`.
  - Worst-case iterations: `⌊log2(n)⌋ + 1` → `O(log n)` time, `O(1)` extra space.
- **Python toolkit:**
  - Only Python built-ins are needed (`list`, `len`, integer floor division `//`).
  - **No integer overflow in Python:** Unlike C++/Java where `(left + right) / 2` can overflow 32-bit signed ints (requiring `left + (right - left) // 2`), Python `int` has arbitrary precision — though `left + (right - left) // 2` is still a good cross-language habit.
  - **Why avoid slicing (`nums[:mid]`):** Slicing a Python list copies `O(n)` elements, silently turning `O(log n)` binary search into `O(n)` time and space. Always pass/move index pointers instead.

---

## 2. Problem Reframing
- **In plain English:** Given a strictly increasing array of integers and a target integer, find the 0-based position of `target` in logarithmic time, or report `-1` if it isn't there.
- **Input → Output:** Given sorted distinct `nums: list[int]` and `target: int`, return the unique index `i` where `nums[i] == target`, or `-1` if `target` does not appear in `nums`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "increasing array `nums` of distinct integers" | Sorted order guarantees monotonicity: `nums[mid] < target` rules out every index `<= mid`, and `nums[mid] > target` rules out every index `>= mid`. |
| "Your algorithm must take `O(log n)` time" | Explicit complexity requirement ruling out `O(n)` linear scan and pointing directly to binary search. |
| `1 <= len(nums) <= 10^4`, distinct elements | Exact-match search with at most 14 comparisons; no duplicate tie-breaking needed (unlike first/last occurrence problems). |

**What this rules out:**
- **Linear scan (`for i, v in enumerate(nums)` or `nums.index(target)`):** Runs in `O(n)`, violating the `O(log n)` requirement.
- **Hash map / set lookup:** Building the map takes `O(n)` time and `O(n)` space on a single query, worse than `O(log n)` time and `O(1)` space.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either iterate linearly through `nums`, or write a binary search with sloppy boundary updates (like `while left < right` or `left = mid` / `right = mid`).
- **Counterexample / Bottleneck:**
  - **Linear scan bottleneck:** Searching for `target = 10^4 - 1` at the end of a length-`10^4` array inspects all `10,000` elements (`O(n)`) instead of at most `14` (`O(log n)`).
  - **Loop-condition bug (`while left < right`):** On `nums = [5], target = 5`, `left = 0, right = 0` never enters the loop and wrongly returns `-1`!
  - **Non-shrinking update bug (`left = mid`):** On `nums = [1, 3], target = 3`, `left = 0, right = 1` gives `mid = 0`, `nums[0] = 1 < 3`. Setting `left = mid` leaves `left = 0, right = 1` unchanged — an **infinite loop**!

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Because `nums` is sorted, a single probe at `mid` classifies **every** element on one side of `mid` at once. You never need to inspect the discarded half again.
- **State / Invariant:**
  - `[left, right]` is a **closed (inclusive)** interval of valid candidate indices.
  - **Loop invariant:** If `target` exists anywhere in `nums`, its index `idx` satisfies `left <= idx <= right`.
  - At initialization (`left = 0, right = len(nums) - 1`), the invariant holds trivially over the entire array.
- **Transition / Progression:**
  - Compute `mid = (left + right) // 2`, which always satisfies `left <= mid <= right`.
  - **Case 1 (`nums[mid] == target`):** Found it — return `mid`.
  - **Case 2 (`nums[mid] < target`):** Since `nums` is increasing, `nums[i] <= nums[mid] < target` for all `i <= mid`. Setting `left = mid + 1` preserves the invariant and strictly shrinks the interval.
  - **Case 3 (`nums[mid] > target`):** Similarly, `nums[i] >= nums[mid] > target` for all `i >= mid`. Setting `right = mid - 1` preserves the invariant and strictly shrinks the interval.
  - Because `mid` is excluded on both branches, `right - left` strictly decreases every iteration; when `left > right`, the candidate interval is empty, proving `target` is absent.

---

## 6. Visual Dry Run
**Case A — Hit:** `nums = [-1, 0, 3, 5, 9, 12]`, `target = 9`

```text
Index:   0   1   2   3   4   5
Value: [-1,  0,  3,  5,  9, 12]

Iter 1: left=0, right=5 -> mid = (0+5)//2 = 2
        nums[2] = 3 < 9  -> discard [0..2], set left = 3

Iter 2: left=3, right=5 -> mid = (3+5)//2 = 4
        nums[4] = 9 == 9 -> MATCH! Return 4.
```

**Case B — Miss:** `nums = [-1, 0, 3, 5, 9, 12]`, `target = 2`

```text
Iter 1: left=0, right=5 -> mid=2, nums[2]=3  > 2 -> right = 1   (window: [0..1])
Iter 2: left=0, right=1 -> mid=0, nums[0]=-1 < 2 -> left  = 1   (window: [1..1])
Iter 3: left=1, right=1 -> mid=1, nums[1]=0  < 2 -> left  = 2   (window: empty)

Loop ends because left (2) > right (1) -> Return -1.
```

---

## 7. Implementation Blueprint
1. **Initialize:** Set inclusive bounds `left = 0` and `right = len(nums) - 1`.
2. **Main loop:** Iterate while `left <= right` (so a single-element interval `left == right` is still checked).
3. **Update / Transition:**
   - Compute `mid = (left + right) // 2`.
   - If `nums[mid] == target`, return `mid`.
   - If `nums[mid] < target`, move `left = mid + 1`.
   - Else (`nums[mid] > target`), move `right = mid - 1`.
4. **Finalize:** If the loop exits without returning, `target` is not in `nums` — return `-1`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single-element array (`len(nums) == 1`): both hit (`[5], 5 -> 0`) and miss (`[5], 2 -> -1` or `[5], 9 -> -1`).
  - `target` at index `0` or index `len(nums) - 1`.
  - `target` strictly smaller than `nums[0]` (ends with `left = 0, right = -1`) or strictly larger than `nums[-1]` (ends with `left = len(nums), right = len(nums) - 1`).
  - Negative numbers in `nums` or `target` (`-10^4 < nums[i], target < 10^4`) — handled naturally since comparison is numeric.
- **Implementation traps:**
  - **Using `while left < right` with `right = len(nums) - 1`:** Skips checking the final candidate when `left == right`.
  - **Updating `left = mid` or `right = mid`:** Causes an infinite loop on 2-element windows because `(left + right) // 2 == left`.
  - **Using `right = len(nums)` with `while left <= right`:** If `target > nums[-1]`, `left` and `right` both reach `len(nums)`, causing an `IndexError` on `nums[mid]`. Keep your interval convention consistent (`[left, right]` closed pairs with `while left <= right`, `mid ± 1`).

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `34. Find First and Last Position of Element in Sorted Array` | Not in repo | Extends exact-match binary search to arrays with duplicates by finding leftmost and rightmost boundaries instead of stopping at the first hit. |
| `74. Search a 2D Matrix` | `run 74` | Applies this exact `O(log N)` closed-interval binary search to a sorted `m x n` grid by mapping a 1D index `mid` to `(mid // n, mid % n)`. |
| `33. Search in Rotated Sorted Array` | `run 33` | Keeps `O(log n)` binary search even when the sorted array has been rotated, by identifying which half of `[left, right]` is strictly sorted before discarding a half. |
| `162. Find Peak Element` | Not in repo | Uses binary search without a globally sorted array by comparing `nums[mid]` with `nums[mid + 1]` to move toward a guaranteed local peak. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. In closed-interval binary search (`right = len(nums) - 1`), why must the loop condition be `left <= right` rather than `left < right`?
2. Why do both updates (`left = mid + 1` and `right = mid - 1`) guarantee termination without ever skipping `target`?
3. What happens if `target` is smaller than every element in `nums` — what are the exact values of `left` and `right` when the loop terminates?

</details>
