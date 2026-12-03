# Preface: 4. Median of Two Sorted Arrays

> **Topic:** `binary-search` · **Difficulty:** Hard · **Core Pattern:** Binary Search on Partition Index

---

## 1. Prerequisites & Core Concepts
### Binary Search on a Partition (Cut) Space
- **What it is:** Instead of searching for a target *value* inside an array, you binary-search for a *cut index* `i` that splits two sorted arrays into a combined left half and right half of equal size.
- **How it works:** Choosing a cut `i` in the shorter array `a` (taking `a[:i]` on the left) uniquely fixes the complementary cut `j = (m + n + 1) // 2 - i` in `b`. Because both arrays are already sorted, the combined partition is valid if and only if every left-side element is `<=` every right-side element—which reduces to checking just two cross-boundary pairs.
- **Key operations & costs:**
  - Array indexing (`a[i - 1]`, `a[i]`, `b[j - 1]`, `b[j]`): `O(1)`
  - Halving the cut range `[low, high]` over `[0, min(m, n)]`: `O(log(min(m, n)))` iterations
  - Overall: `O(log(min(m, n)))` time, `O(1)` extra space
- **Python toolkit:** This solution relies purely on Python built-ins—no standard library imports are needed:
  - `float("-inf")` / `float("inf")`: clean sentinels for empty partitions on either side of a cut, avoiding nested `if/else` boundary branches when computing `max`/`min` and cross-boundary comparisons.
  - `a, b = b, a`: tuple unpacking to enforce `len(a) <= len(b)` in one step.
  - `(m + n + 1) // 2`: integer floor division that places the extra element in the left half when `m + n` is odd, unifying odd and even partition sizing.

---

## 2. Problem Reframing
- **In plain English:** Two sorted arrays are given separately. Without merging them, find the value(s) that would sit in the exact middle if both arrays were combined into one sorted array.
- **Input → Output:** Given sorted integer arrays `nums1` (length `m`) and `nums2` (length `n`) with `m + n >= 1`, return a `float`: the single middle element when `m + n` is odd, or the average of the two middle elements when `m + n` is even. One array may be empty (`m == 0` or `n == 0`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Your algorithm must run in `O(log(m + n))` time" | Eliminates any full or partial linear merge (`O(m + n)`). You must discard half of a search space each step. |
| `0 <= m, n <= 1000`, `1 <= m + n <= 2000`, both arrays sorted | Sorted inputs + logarithmic target strongly signal binary search; one array can be empty, so boundary sentinels are essential. |
| Asking for the **median** (a fixed rank `(m + n) // 2`) | A median only depends on partitioning elements into a smaller half and a larger half—you never need the internal order inside either half. |

**What this rules out:**
- **Two-pointer merge (`O(m + n)`):** Advancing pointers until `(m + n) // 2` uses `O(1)` space, but fails the `O(log(m + n))` time requirement.
- **Two-heap median (`O((m + n) log(m + n))`):** Designed for dynamic unsorted streams; here the arrays are already static and sorted.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Run the merge step of merge sort with two pointers up to index `(m + n) // 2` and read the middle one or two values—or concatenate and sort.
- **Counterexample / Bottleneck:** Even without allocating a merged array, stepping two pointers from `0` to `(m + n) // 2` inspects `Theta(m + n)` elements (e.g., `nums1 = [1, 2, ..., 1000]`, `nums2 = [1001, ..., 2000]` still steps through all 1000 elements of `nums1`), violating the required `O(log(m + n))` runtime.
- **Secondary trap (binary-searching the longer array):** If you binary-search cut `i` in the *longer* array `b`, `j = half - i` can become negative or exceed `len(a)`. Always swap first so `len(a) <= len(b)` guarantees `0 <= j <= len(b)` for every `0 <= i <= len(a)`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** The median is completely determined by a clean cut that separates the combined `m + n` elements into a left group of size `half = (m + n + 1) // 2` and a right group of size `(m + n) - half` such that `max(left_group) <= min(right_group)`.
- **State / Invariant:**
  - `a` is always the shorter array (`m <= n`); `low` and `high` bracket the valid cut indices `i` in `[0, m]`.
  - Cut `i` puts `i` elements of `a` (`a[:i]`) on the left and `m - i` (`a[i:]`) on the right.
  - Complementary cut `j = half - i` puts `j` elements of `b` (`b[:j]`) on the left and `n - j` (`b[j:]`) on the right, preserving `i + j == half`.
  - The four boundary neighbors around the cuts are:
    - `a_left = a[i - 1]` (or `-inf` if `i == 0`), `a_right = a[i]` (or `+inf` if `i == m`)
    - `b_left = b[j - 1]` (or `-inf` if `j == 0`), `b_right = b[j]` (or `+inf` if `j == n`)
- **Transition / Progression:** Because `a_left <= a_right` and `b_left <= b_right` already hold by sortedness, only two cross-checks remain:
  - If `a_left > b_right`, we took too many elements from `a` → shrink right bound (`high = i - 1`).
  - If `b_left > a_right`, we took too few elements from `a` → raise left bound (`low = i + 1`).
  - Otherwise both `a_left <= b_right` and `b_left <= a_right` hold, so the partition is valid and the median is read directly from the four neighbors.

---

## 6. Visual Dry Run
Input: `nums1 = [1, 3]`, `nums2 = [2]` (Example 1)

```text
Swap so a is shorter: a = [2] (m = 1), b = [1, 3] (n = 2)
Total = 3 (odd)  ->  half = (1 + 2 + 1) // 2 = 2
Search range for cut i in a: low = 0, high = 1

Step 1: i = (0 + 1) // 2 = 0,  j = 2 - 0 = 2
  a:  []     | [2]        a_left = -inf, a_right = 2
  b:  [1, 3] | []         b_left = 3,    b_right = +inf
  Check: a_left (-inf) > b_right (+inf)? No.
         b_left (3)    > a_right (2)?    YES -> i is too small!
  Action: low = i + 1 = 1

Step 2: i = (1 + 1) // 2 = 1,  j = 2 - 1 = 1
  a:  [2] | []            a_left = 2, a_right = +inf
  b:  [1] | [3]           b_left = 1, b_right = 3
  Check: a_left (2) > b_right (3)?    No.
         b_left (1) > a_right (+inf)? No.
  Action: VALID PARTITION!
          Combined left  = {1, 2}, max = max(2, 1) = 2
          Combined right = {3},    min = min(+inf, 3) = 3
          Total is odd -> return float(2) = 2.0
```

---

## 7. Implementation Blueprint
1. **Initialize:** Assign `a, b = nums1, nums2` and swap them if `len(a) > len(b)` so `m = len(a) <= n = len(b)`. Compute `half = (m + n + 1) // 2` and set inclusive cut bounds `low = 0`, `high = m`.
2. **Main loop:** While `low <= high`, compute midpoint cut `i = (low + high) // 2` and complementary cut `j = half - i`.
3. **Evaluate boundaries & transition:**
   - Read `a_left`, `a_right`, `b_left`, `b_right` using `-inf` when a cut is at `0` and `+inf` when a cut is at the array length.
   - If `a_left > b_right`, move cut left (`high = i - 1`).
   - Else if `b_left > a_right`, move cut right (`low = i + 1`).
   - Else the partition is valid: break out and compute the median.
4. **Finalize:** If `(m + n) % 2 == 1`, return `float(max(a_left, b_left))`; otherwise return `(max(a_left, b_left) + min(a_right, b_right)) / 2`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - One empty array (e.g., `nums1 = [], nums2 = [1]`): `a` is `[]`, `m = 0`, `low = high = 0`, `i = 0`, `j = half`; `-inf`/`+inf` sentinels make the loop succeed in one iteration.
  - Non-overlapping ranges (e.g., `[1, 2]` and `[10, 20]`): cut lands at `i = 0` or `i = m`, relying directly on sentinels.
  - All duplicate elements (e.g., `[2, 2]` and `[2, 2]`): strict `>` checks (`a_left > b_right`, `b_left > a_right`) immediately accept equality and terminate cleanly.
- **Implementation traps:**
  - **Forgetting to swap so `len(a) <= len(b)`:** Causes `IndexError` or negative indexing (`b[-1]`) when `j` falls outside `[0, n]`.
  - **Setting `high = m - 1` instead of `m`:** Misses the valid partition where all `m` elements of `a` belong in the left half.
  - **Using `half = (m + n) // 2` instead of `(m + n + 1) // 2`:** Puts the odd median in the *right* half (`min(a_right, b_right)`), breaking the `max(a_left, b_left)` return formula.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `295. Find Median from Data Stream` | `run 295` | Maintains the exact same balanced left/right half invariant to compute the median, but uses two heaps for dynamic insertions rather than binary search on static sorted arrays. |
| `378. Kth Smallest Element in a Sorted Matrix` | Not in repo | Finds an order statistic across sorted data without flattening, using binary search over value space instead of partition index. |
| `668. Kth Smallest Number in Multiplication Table` | Not in repo | Another logarithmic order-statistic search that avoids materializing the combined sorted sequence. |
| `704. Binary Search` | `run 704` | Foundational value-based binary search; contrasts with searching over partition boundaries (`[0, m]`) here. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why must you always run the binary search on the *shorter* array, and what range of cut indices `[low, high]` must be searched?
2. Given cuts `i` and `j`, what two inequalities guarantee the partition is valid, and why do we not need to check `a_left <= a_right` or `b_left <= b_right`?
3. Why is `half = (m + n + 1) // 2` preferred, and how do the return expressions differ for odd vs. even `m + n`?

</details>
