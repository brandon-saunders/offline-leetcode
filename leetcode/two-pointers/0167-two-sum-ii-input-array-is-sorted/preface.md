# Preface: 167. Two Sum II - Input Array Is Sorted

> **Topic:** `two-pointers` · **Difficulty:** Medium · **Core Pattern:** Converging Two Pointers on a Sorted Array

---

## 1. Prerequisites & Core Concepts
### Converging Two Pointers on Sorted Data
- **What it is:** A linear-time search technique that places two indices (`left` at the minimum element, `right` at the maximum element) and moves one inward at a time using monotonicity to eliminate an entire row or column of candidate pairs per step.
- **How it works:** Because the array is sorted in nondecreasing order, incrementing `left` can only *increase* (or keep equal) the pair sum `numbers[left] + numbers[right]`, while decrementing `right` can only *decrease* (or keep equal) it. That directional guarantee turns an `O(n^2)` search space of all pairs into an `O(n)` walk from opposite ends.
- **Key operations & costs:**
  - Array indexing `numbers[left]`, `numbers[right]`: `O(1)`
  - Pair sum check and single pointer move: `O(1)`
  - Total convergence across `n` elements: `O(n)` time, `O(1)` auxiliary space
- **Python toolkit:** No standard-library imports are required — pure Python list indexing and integer pointers suffice.
  - Remember Python lists are **0-indexed**, while this problem asks for **1-based** indices: convert right at the return site (`[left + 1, right + 1]`) so all loop bounds stay standard 0-based.

---

## 2. Problem Reframing
- **In plain English:** Given a nondecreasing integer array and a target integer, locate the unique pair of distinct positions whose values sum to `target`, using only `O(1)` extra space.
- **Input → Output:** Sorted `numbers: list[int]` (`len >= 2`) and `target: int` → `[index1, index2]` in **1-based** indexing with `1 <= index1 < index2 <= len(numbers)`. Exactly one valid pair is guaranteed to exist.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| **"already sorted in nondecreasing order"** | Monotonicity lets you adjust a pair sum up or down deterministically with `left++` or `right--` |
| **"must use constant extra space"** | Explicitly forbids an `O(n)` hash map (`dict`) like in unsorted Two Sum |
| `2 <= len(numbers) <= 3 * 10^4` | `O(n^2)` brute force (`~4.5 * 10^8` pairs) is too slow; `O(n)` two pointers runs in at most `30,000` steps |
| **"two distinct positions" / "cannot use the same element twice"** | Strict loop condition `while left < right` guarantees `left != right` |

**What this rules out:**
- **Hash map lookup (`O(n)` time, `O(n)` space):** Optimal for unsorted `1. Two Sum`, but explicitly disallowed here by the `O(1)` extra-space constraint.
- **Binary search per element (`O(n log n)` time, `O(1)` space):** Meets the space limit, but wastes a `log n` factor by ignoring that the complement shrinks monotonically as `left` moves right.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Reach for the classic `1. Two Sum` hash map (`seen[value] = index`), or try nested loops (`for i ... for j ...`) to keep space `O(1)`.
- **Counterexample / Bottleneck:**
  - **Hash map:** On `n = 30,000` elements, storing seen values allocates `O(n)` memory, violating the mandatory `O(1)` auxiliary space requirement.
  - **Nested loops:** On `numbers = [0, 0, ..., 0, 1, 1]` of length `30,000` with `target = 2`, the answer sits at the very end; nested loops perform `30,000 * 29,999 / 2 ≈ 4.5 × 10^8` checks, whereas two pointers finishes in `29,998` steps.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Visualize all candidate pairs `(i, j)` with `i < j` as an upper-triangular matrix whose sums increase going down (larger `i`) and going right (larger `j`). Starting at the top-right corner `(0, n - 1)`:
  - If `numbers[left] + numbers[right] < target`, even pairing `numbers[left]` with the **largest** remaining number (`numbers[right]`) is too small, so `numbers[left]` can **never** pair with any smaller index in `[left + 1, right]`. Discard `left` safely (`left += 1`).
  - If `numbers[left] + numbers[right] > target`, even pairing `numbers[right]` with the **smallest** remaining number (`numbers[left]`) is too large, so `numbers[right]` can **never** pair with any larger index in `[left, right - 1]`. Discard `right` safely (`right -= 1`).
- **State / Invariant:** At the start of every iteration, the unique valid pair `(ans_l, ans_r)` is guaranteed to satisfy `left <= ans_l < ans_r <= right`. We never discard either endpoint of the true answer.
- **Transition / Progression:** Each non-matching step eliminates an entire row (`left += 1`) or column (`right -= 1`) of the pair space, shrinking `right - left` by `1` until `numbers[left] + numbers[right] == target`.

---

## 6. Visual Dry Run
Tracing Example 1: `numbers = [2, 7, 11, 15]`, `target = 9`.

```text
Index (0-based):  0    1    2    3
Value:           [2,   7,  11,  15]
                  L              R

Step 1: L=0 (2),  R=3 (15) -> total = 17 > 9
        Even with smallest remaining value (2), 15 is too big -> discard R (R=2)

Step 2: L=0 (2),  R=2 (11) -> total = 13 > 9
        Even with smallest remaining value (2), 11 is too big -> discard R (R=1)

Step 3: L=0 (2),  R=1 (7)  -> total = 9 == 9  MATCH!
        Convert 0-based (0, 1) to 1-based -> return [1, 2]
```

---

## 7. Implementation Blueprint
1. **Initialize:** Set `left = 0` and `right = len(numbers) - 1`.
2. **Main loop:** Iterate while `left < right`.
3. **Update / Transition:** Compute `total = numbers[left] + numbers[right]`:
   - If `total == target`: return `[left + 1, right + 1]` (converting to 1-based indices).
   - If `total < target`: increment `left` by `1` to increase the sum.
   - Else (`total > target`): decrement `right` by `1` to decrease the sum.
4. **Finalize:** Return `[]` as a defensive fallback after the loop (unreachable under the problem guarantee that exactly one solution exists).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Minimum length `n = 2` (Example 3: `[-1, 0], target = -1`): matches on the very first check and returns `[1, 2]`.
  - Duplicate values forming the target (`[3, 3], target = 6` or `[1, 4, 4, 9], target = 8`): `left < right` still finds the two distinct positions `[1, 2]` or `[2, 3]` cleanly.
  - Negative numbers and negative targets (`[-10, -5, -2, 0], target = -7`): monotonicity holds identically for negative integers; no special casing needed.
- **Implementation traps:**
  - **Returning 0-based `[left, right]` instead of 1-based `[left + 1, right + 1]`:** The most common bug on this problem.
  - **Using `while left <= right`:** Risks pairing an element with itself if `2 * numbers[left] == target` (violating "distinct positions").
  - **Short-circuiting when `numbers[left] > target`:** Wrong when negative numbers exist! For example, `[-5, -3], target = -8` has `numbers[0] = -5 > -8` yet the pair sums to `-8`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `1. Two Sum` | `run 1` | Same pair-sum goal, but unsorted input and 0-based output—solved with an `O(n)`-space hash map instead of two pointers. |
| `15. 3Sum` | `run 15` | Sorts the array, fixes one number, and runs this exact two-pointer squeeze on the suffix while skipping duplicate triplets. |
| `16. 3Sum Closest` | Not in repo | Uses the same sorted inward two-pointer loop, tracking the sum with minimum `abs(total - target)` instead of exact equality. |
| `11. Container With Most Water` | `run 11` | Same opposite-end elimination proof: each step discards the endpoint that cannot improve the objective. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Prove why incrementing `left` when `numbers[left] + numbers[right] < target` can never skip the true answer.
2. Why would early-stopping when `numbers[left] > target` fail on valid inputs?
3. What two requirements separate `167. Two Sum II` from `1. Two Sum`, and how do they change both the algorithm and the return value?

</details>
