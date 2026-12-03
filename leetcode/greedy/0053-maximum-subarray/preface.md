# Preface: 53. Maximum Subarray

> **Topic:** `greedy` · **Difficulty:** Medium · **Core Pattern:** Kadane's Algorithm (Greedy / 1D DP)

---

## 1. Prerequisites & Core Concepts

### Kadane's Algorithm (Local-vs-Global Greedy DP)
- **What it is:** A single-pass algorithm that finds the maximum-sum contiguous nonempty subarray by deciding at every element whether to extend the best subarray ending at the previous index or discard it and start fresh.
- **How it works:** Any subarray ending at index `i` is either `[nums[i]]` alone, or a nonempty subarray ending at `i - 1` followed by `nums[i]`. If the best sum ending at `i - 1` is negative, carrying it forward strictly hurts index `i`, so dropping it is always optimal.
- **Key operations & costs:**
  - Update best sum ending at `i` (`max(nums[i], ending + nums[i])`): $O(1)$
  - Update global maximum (`max(best, ending)`): $O(1)$
  - Single pass across `nums`: $O(n)$ time, $O(1)$ space
- **Python toolkit:**
  No standard-library imports are needed—this solution uses Python built-ins only (`range`, `len`, `max`, and two integer scalars; `float("-inf")` is useful only if you also implement the divide-and-conquer follow-up).
  - Initialize `ending = best = nums[0]` and iterate `for i in range(1, len(nums)):` (or `for num in nums[1:]:` if $O(n)$ slice overhead is avoided via indexing).
  - Avoid initializing `best = 0`, which breaks when every element in `nums` is negative.

### Divide and Conquer (Follow-Up Pattern)
- **What it is:** Recursively split `nums[left..right]` at `mid`; the optimal subarray lies entirely in the left half, entirely in the right half, or crosses `mid`.
- **How it works:** Compute the crossing candidate by scanning outward from `mid` leftwards (best suffix) and from `mid + 1` rightwards (best prefix), then sum them.
- **Key operations & costs:** $O(n)$ cross-scan per level across $O(\log n)$ levels → $O(n \log n)$ time and $O(\log n)$ recursion stack space.

---

## 2. Problem Reframing
- **In plain English:** Pick a contiguous slice of at least one element from an array of positive, zero, and negative integers so that the sum of its elements is as large as possible.
- **Input → Output:** Given a nonempty integer array `nums` (which may contain all negative values), return a single integer equal to the maximum sum of any nonempty contiguous subarray.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "largest possible sum of a nonempty contiguous subarray" | Classic contiguous-optimization objective; look at subarrays parameterized by their right endpoint `i`. |
| `1 <= nums.length <= 10^5` | Eliminates $O(n^2)$ pair enumeration ($\sim 5 \times 10^9$ pairs); requires $O(n)$ (or $O(n \log n)$ for the follow-up). |
| `-10^4 <= nums[i] <= 10^4` | Presence of negative numbers breaks sliding-window monotonicity; sums can dip and recover later. |
| "nonempty" | Returning `0` for an empty slice is forbidden; all-negative inputs must return the single largest (least negative) element. |

**What this rules out:**
- **Variable-size sliding window:** Shrinking from the left requires a monotonic invariant (e.g., all non-negative numbers). With negatives, you cannot tell whether shrinking the left edge will raise or lower future sums.
- **Sorting:** Sorting destroys original element adjacency, which is required for a contiguous subarray.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either (a) check every `(i, j)` subarray with a running sum, or (b) reset the running sum whenever you encounter a negative number.
- **Counterexample / Bottleneck:**
  - *Enumerating all `(i, j)` pairs* takes $O(n^2)$ time—for `n = 10^5`, that is $\sim 5 \times 10^9$ iterations, which times out.
  - *Resetting whenever `nums[i] < 0` fails on* `nums = [2, -1, 2]`: resetting at `-1` yields `2`, missing `[2, -1, 2]` with sum `3`. A negative element is worth absorbing as long as the *cumulative* running sum stays positive!
  - *Resetting `ending = 0` before updating `best` (or initializing `best = 0`) fails on* `nums = [-3, -1, -2]`: it returns `0` instead of the required nonempty subarray answer `-1`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** A prefix with a negative sum is pure dead weight for anything that comes after it; a prefix with a positive sum is always worth keeping—even if it contains negative numbers inside it.
- **State / Invariant:**
  - `ending`: Maximum sum of any **nonempty** contiguous subarray that ends *exactly* at the current index `i`.
  - `best`: Maximum value `ending` has attained over all indices `0 .. i` (which equals the maximum sum of any nonempty subarray contained inside `nums[0..i]`).
- **Transition / Progression:**
  - Base case at `i = 0`: the only nonempty subarray ending at `0` is `[nums[0]]`, so `ending = best = nums[0]`.
  - Step `i`: `ending = max(nums[i], ending + nums[i])`. Notice `ending + nums[i] > nums[i]` if and only if the previous `ending > 0`. Then `best = max(best, ending)`.
  - Left-to-right order works because `ending` at `i` depends solely on `ending` at `i - 1`, letting us collapse an $O(n)$ DP table into a single variable.

---

## 6. Visual Dry Run
Trace on Example 1: `nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]`:

```text
Start: ending = -2, best = -2   (subarray [-2])
```

| `i` | `nums[i]` | `ending + nums[i]` | New `ending = max(nums[i], prev + nums[i])` | Decision | `best` | Best Subarray Ending at `i` |
| :---: | :---: | :---: | :---: | --- | :---: | --- |
| `0` | `-2` | — | `-2` | Init | `-2` | `[-2]` |
| `1` | `1` | `-1` | `1` | **Restart** (`prev < 0`) | `1` | `[1]` |
| `2` | `-3` | `-2` | `-2` | Extend (`prev > 0`) | `1` | `[1, -3]` |
| `3` | `4` | `2` | `4` | **Restart** (`prev < 0`) | `4` | `[4]` |
| `4` | `-1` | `3` | `3` | Extend (`prev > 0`) | `4` | `[4, -1]` |
| `5` | `2` | `5` | `5` | Extend | `5` | `[4, -1, 2]` |
| `6` | `1` | `6` | `6` | Extend (new global best!) | `6` | `[4, -1, 2, 1]` |
| `7` | `-5` | `1` | `1` | Extend (still `+1` net!) | `6` | `[4, -1, 2, 1, -5]` |
| `8` | `4` | `5` | `5` | Extend | `6` | `[4, -1, 2, 1, -5, 4]` |

Final result: `best = 6` (from `[4, -1, 2, 1]`). Notice at `i = 4` (`nums[4] = -1`), extending keeps `ending = 3 > 0`, which unlocks `3 + 2 + 1 = 6` at `i = 6`.

---

## 7. Implementation Blueprint
1. **Initialize:** Set both `ending` and `best` to `nums[0]`.
2. **Main loop:** Iterate `i` from `1` to `len(nums) - 1`.
3. **Update / Transition:**
   - Set `ending` to the larger of `nums[i]` (start a new subarray here) and `ending + nums[i]` (extend the previous subarray).
   - Set `best` to the larger of `best` and `ending`.
4. **Finalize:** Return `best`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single element (`nums = [1]` or `nums = [-5]`): Loop never runs; returns `nums[0]` directly.
  - All negative values (`nums = [-8, -3, -6, -2, -5]`): Every step restarts at `nums[i]`; `best` accurately captures `-2`.
  - All positive values (`nums = [5, 4, 7, 8]`): Every step extends; `best` equals the entire array sum.
- **Implementation traps:**
  - **Initializing `best = 0` or `ending = 0`:** Breaks on all-negative arrays by returning `0` (representing an illegal empty subarray). Always seed from `nums[0]`.
  - **Using `nums[1:]` slicing:** Creates an unnecessary $O(n)$ shallow copy in Python; use `range(1, len(nums))` to keep auxiliary space strictly $O(1)$.
  - **In the Divide-and-Conquer follow-up:** Computing `left_suffix` must scan *downward* from `mid` to `left`, and `right_prefix` *upward* from `mid + 1` to `right`, both initialized to `float("-inf")` so both sides include at least one element touching the split.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `918. Maximum Sum Circular Subarray` | Not in repo | Direct circular extension of Kadane's: run Kadane for both max and min subarrays (`total - min_subarray` handles wrap-around, except when all elements are negative). |
| `152. Maximum Product Subarray` | `run 152` | Same contiguous subarray framing, but multiplying two negatives flips signs, so you must track *both* `cur_max` and `cur_min` ending at `i`. |
| `121. Best Time to Buy and Sell Stock` | `run 121` | Equivalent to running Kadane's algorithm on the adjacent daily price differences `prices[i] - prices[i - 1]` (allowing empty profit `0`). |
| `134. Gas Station` | `run 134` | Applies the same "discard a negative running prefix and restart at `i + 1`" greedy principle on a circular array of net gains. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. What does `ending` represent at index `i`, and under what exact condition does Kadane's algorithm restart at `nums[i]`?
2. Why does initializing `ending = best = 0` fail, and what minimal input exposes that bug?
3. In the Divide-and-Conquer follow-up, why must the crossing-subarray scan start at `mid` (going left) and `mid + 1` (going right) rather than from the outer boundaries?

</details>
