# Preface: 213. House Robber II

> **Topic:** `1d-dp` · **Difficulty:** Medium · **Core Pattern:** Circular Decomposition + 1D Rolling DP

---

## 1. Prerequisites & Core Concepts
### Circular-to-Linear Decomposition + 1D Rolling DP
- **What it is:** A problem-reduction pattern that removes a wrap-around adjacency constraint between index `0` and index `n - 1` by splitting the circle into two overlapping linear intervals, then solving each with standard space-optimized 1D DP.
- **How it works:** In a cycle, any valid independent set can include house `0`, or include house `n - 1`, or include neither — it can **never** include both. Dropping house `n - 1` covers all solutions that *may* rob house `0` (plus those that rob neither); dropping house `0` covers all solutions that *may* rob house `n - 1` (plus those that rob neither). Their union covers 100% of valid circular selections while reducing both subproblems to straight-line House Robber.
- **Key operations & costs:**

| Operation | Cost | Notes |
| --- | --- | --- |
| Single-house guard (`len(nums) == 1`) | `O(1)` | Required because excluding an endpoint leaves an empty range |
| Linear helper `path_best(start, stop)` | `O(n)` time, `O(1)` space | Uses index bounds `[start, stop)` instead of list slicing |
| Two passes + `max` | `O(n)` time, `O(1)` space | `2(n - 1)` iterations total, zero slice allocations |

- **Python toolkit:** No standard-library imports are needed — this problem relies purely on Python built-ins:
  - `range(start, stop)` scans a half-open slice of `nums` in `O(1)` auxiliary space (whereas `nums[:-1]` and `nums[1:]` allocate `O(n)` copy lists).
  - `max(a, b)` selects both the per-house take/skip decision and the better of the two linear subproblems.
  - Tuple unpacking (`two_back, previous = previous, current`) advances the rolling DP window in one line.

---

## 2. Problem Reframing
- **In plain English:** You have a ring of non-negative numbers where the first and last positions are neighbors. Pick a subset of positions with maximum total sum such that no two chosen positions are adjacent around the ring.
- **Input → Output:** Given `nums: list[int]` (`1 <= len(nums) <= 100`, `0 <= nums[i] <= 1000`), return an `int` equal to the maximum valid sum. When `len(nums) == 1`, that single house has no distinct neighbor and may be selected directly (`nums[0]`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Houses stand in a **circle**" + "first and last houses are neighbors too" | Cycle breaks standard left-to-right DP because the choice at `0` constrains `n - 1`; split into endpoint-excluded linear ranges |
| Identical local rule to House Robber ("no adjacent pair") | Reuse the exact `O(n)` time, `O(1)` space take-or-skip rolling DP as a helper subroutine |
| `1 <= len(nums) <= 100` | Two `O(n)` linear passes cost at most ~200 operations; `O(2^n)` recursion still times out |
| "A single house may be selected when it is the only house" | Explicit boundary cue: handle `len(nums) == 1` before forming `[0, n - 1)` and `[1, n)` |

**What this rules out:**
- **Single-pass linear DP with a post-hoc adjustment:** Running straight-line DP once and trying to "fix" a conflict between `0` and `n - 1` afterwards can miss a completely different interior selection.
- **Slicing `nums[:-1]` and `nums[1:]` when strict `O(1)` space is desired:** Slicing works logically, but copies `n - 1` elements twice (`O(n)` space); passing `(start, stop)` bounds keeps auxiliary memory strictly `O(1)`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:**
  1. *Run linear House Robber once and patch the conflict:* If both `nums[0]` and `nums[-1]` were picked, subtract `min(nums[0], nums[-1])`.
  2. *Forget the `n == 1` guard:* Blindly call `max(path_best(0, n - 1), path_best(1, n))`.
- **Counterexample / Bottleneck:**
  - **Post-hoc subtraction fails on `nums = [2, 3, 2]`:** Linear DP picks indices `0` and `2` (`2 + 2 = 4`). Subtracting `min(2, 2) = 2` leaves `2`, completely missing index `1` (`3`), which wasn't part of the linear solution because `2 + 2 > 3`.
  - **Missing `n == 1` guard fails on `nums = [5]`:** Both `range(0, 0)` and `range(1, 1)` are empty, so both helper calls return `0` instead of `5`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** The circle only adds **one** extra edge: `(0, n - 1)`. Because house `0` and house `n - 1` cannot both be robbed, every valid circular subset is a valid linear subset of either `nums[0 .. n-2]` (forbidding house `n - 1`) or `nums[1 .. n-1]` (forbidding house `0`).
- **State / Invariant:** Inside `path_best(start, stop)` for a fixed half-open range `[start, stop)`:
  - `previous` = maximum non-adjacent sum using elements in `nums[start .. index - 1]`.
  - `two_back` = maximum non-adjacent sum using elements in `nums[start .. index - 2]`.
  - Across the two calls: `path_best(0, n - 1)` optimizes over all valid circular subsets that exclude `n - 1`; `path_best(1, n)` optimizes over all valid circular subsets that exclude `0`.
- **Transition / Progression:** Within each pass, iterate `index` from `start` to `stop - 1` and compute `current = max(previous, two_back + nums[index])`, then shift `(two_back, previous) = (previous, current)`. Taking the maximum of the two passes yields the exact circular optimum.

---

## 6. Visual Dry Run
Tracing Example 2: `nums = [1, 2, 3, 1]` (`n = 4`)

```text
Circle:  [1] — [2] — [3] — [1]
          └─────────────────┘  (cannot pick both index 0 and index 3)

Pass 1: exclude last house -> range [0, 3) => [1, 2, 3]
  idx | val | two_back | previous | max(prev, two_back + val) | next (two_back, prev)
  ----+-----+----------+----------+---------------------------+----------------------
   0  |  1  |    0     |    0     | max(0, 0 + 1) = 1         | (0, 1)
   1  |  2  |    0     |    1     | max(1, 0 + 2) = 2         | (1, 2)
   2  |  3  |    1     |    2     | max(2, 1 + 3) = 4         | (2, 4)   => Pass 1 = 4

Pass 2: exclude first house -> range [1, 4) => [2, 3, 1]
  idx | val | two_back | previous | max(prev, two_back + val) | next (two_back, prev)
  ----+-----+----------+----------+---------------------------+----------------------
   1  |  2  |    0     |    0     | max(0, 0 + 2) = 2         | (0, 2)
   2  |  3  |    0     |    2     | max(2, 0 + 3) = 3         | (2, 3)
   3  |  1  |    2     |    3     | max(3, 2 + 1) = 3         | (3, 3)   => Pass 2 = 3

Answer: max(Pass 1, Pass 2) = max(4, 3) = 4
```

- **Key decision:** Pass 1 allows index `0` (`1`) to pair with index `2` (`3`) for `4`, while Pass 2 tests whether index `3` (`1`) unlocks a better combination without index `0` (it only reaches `3`). Both passes are necessary because we don't know upfront which endpoint belongs to the optimal solution.

---

## 7. Implementation Blueprint
1. **Initialize / Base Guard:** If `len(nums) == 1`, return `nums[0]` immediately.
2. **Define Linear Helper:** Write `path_best(start, stop)` initialized with `two_back = 0` and `previous = 0`.
3. **Main Loop & Transition (inside helper):**
   - Loop `index` over `range(start, stop)`.
   - Compute `current = max(previous, two_back + nums[index])`.
   - Update `two_back, previous = previous, current`.
   - Return `previous`.
4. **Finalize:** Return `max(path_best(0, len(nums) - 1), path_best(1, len(nums)))`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single house (`[7]` → `7`): must be caught before splitting, otherwise both ranges are empty and return `0`.
  - Two houses (`[4, 9]` → `9`): `path_best(0, 1)` evaluates `[4]` (`4`) and `path_best(1, 2)` evaluates `[9]` (`9`); `max(4, 9) = 9` works cleanly.
  - Three houses (`[2, 3, 2]` → `3`): every pair is adjacent in a 3-cycle, so only one house can be picked; both ranges `[2, 3]` and `[3, 2]` correctly return `3`.
  - All zeros (`[0, 0, 0]` → `0`): both passes return `0`.
- **Implementation traps:**
  - **Off-by-one range bounds:** Using `range(0, n)` instead of `range(0, n - 1)` forgets to exclude the last house; using `range(1, n - 1)` accidentally excludes *both* endpoints and misses valid solutions that include index `n - 1`.
  - **Assuming "exclude last" forces picking index `0`:** `path_best(0, n - 1)` does *not* force picking index `0` — it merely *forbids* index `n - 1`. Solutions that skip both endpoints are validly considered in both passes.
  - **Extra space from slicing:** Passing `nums[:-1]` and `nums[1:]` allocates `O(n)` memory; use index bounds `(start, stop)` to keep space `O(1)`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `198. House Robber` | `run 198` | The straight-line base problem that runs verbatim inside `path_best`. |
| `740. Delete and Earn` | Not in repo | Another reduction onto linear House Robber, transforming value adjacency instead of circular adjacency. |
| `918. Maximum Sum Circular Subarray` | Not in repo | Another circular-array 1D DP problem, resolved by splitting into non-wrapping vs. wrap-around cases. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why do the two ranges `[0, n - 1)` and `[1, n)` cover *all* valid circular selections, including those that rob neither house `0` nor house `n - 1`?
2. Why does the two-pass decomposition fail for `len(nums) == 1` if you omit the early return?
3. How do you avoid `O(n)` auxiliary memory when running linear House Robber on both sub-ranges?

</details>
