# Preface: 152. Maximum Product Subarray

> **Topic:** `1d-dp` · **Difficulty:** Medium · **Core Pattern:** Dual-Extreme 1D DP (Kadane's Variant)

---

## 1. Prerequisites & Core Concepts
### 1D Dynamic Programming with Rolling Extremes (Kadane's Variant)
- **What it is:** A single-pass dynamic programming pattern that tracks the optimal property of a contiguous subarray *ending at the current index*, compressing an `O(n)` DP table into `O(1)` scalar variables.
- **How it works:** Standard Kadane's algorithm only needs the running maximum because addition is monotonic (adding any number preserves order: if `a >= b`, then `a + x >= b + x`). Multiplication breaks monotonicity whenever `x < 0` because multiplying by a negative number reverses inequality order (`a >= b` becomes `a * x <= b * x`). Tracking **both** the running minimum (`low`) and running maximum (`high`) ending at index `i` preserves everything needed to compute index `i + 1`.
- **Key operations & costs:**

| Operation | Cost | Notes |
| --- | --- | --- |
| Compute candidate products (`val * low`, `val * high`) | `O(1)` | Must evaluate both *before* mutating `low` or `high` |
| Update `low`, `high`, `best` via `min` / `max` | `O(1)` | Three-way comparison handles positive, negative, and zero |
| Full scan over `nums` | `O(n)` time, `O(1)` space | Single left-to-right pass, no auxiliary arrays |

- **Python toolkit:** No standard-library imports are needed — this problem relies purely on Python built-ins:
  - `min(a, b, c)` and `max(a, b, c)` accept three arguments directly for clean three-way candidate selection.
  - Parallel unpacking (`from_low, from_high = value * low, value * high`) snapshots both products from the previous step so updating `low` never corrupts the computation of `high`.
  - `range(1, len(nums))` iterates from the second element after seeding state with `nums[0]`.

---

## 2. Problem Reframing
- **In plain English:** Given an integer array that may include positive numbers, negative numbers, and zeros, pick a nonempty contiguous slice whose elements multiply to the largest possible value. You cannot skip elements inside the slice.
- **Input → Output:** Given `nums: list[int]` (`len(nums) >= 1`), return a single `int` equal to the maximum product over all nonempty contiguous subarrays `nums[l..r]`. Because the array is always nonempty and a single element counts as a valid subarray, an answer always exists (and may be negative or `0`, e.g. `[-5]` → `-5`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "nonempty **contiguous subarray**" + "greatest product" | Classic Kadane / ending-at-index-`i` 1D DP: at each index, either extend the previous subarray or restart at `nums[i]` |
| `1 <= len(nums) <= 2 * 10^4` | `O(n^2)` enumerates ~`2 * 10^8` subarrays and risks TLE; aim for `O(n)` time and `O(1)` space |
| `-10 <= nums[i] <= 10` (negatives and zeros present) | A negative element flips the most negative product into the largest positive product; zeros act as hard resets |
| Answer fits in a signed 32-bit integer | No arbitrary-precision overflow worries in Python, though products can grow rapidly in magnitude |

**What this rules out:**
- **Sliding window:** Product monotonicity does not hold when negatives and zeros appear — shrinking the left end can unpredictably flip signs or require dividing by `0`.
- **Standard single-state Kadane's:** Tracking only the maximum ending at `i` discards deep negative products that could become the global best one negative element later.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:**
  1. *Brute force:* Try every `(start, end)` pair and accumulate the running product (`O(n^2)` time). With `n = 20,000`, that is ~`2 * 10^8` iterations.
  2. *Max-only Kadane's:* Adapt Maximum Subarray directly with `high = max(value, high * value)`.
- **Counterexample / Bottleneck:** Consider `nums = [-2, 3, -4]`.
  - Max-only Kadane's traces:
    - `i = 0` (`-2`): `high = -2`, `best = -2`
    - `i = 1` (`3`): `high = max(3, -2 * 3) = 3`, `best = 3` (drops `-6`!)
    - `i = 2` (`-4`): `high = max(-4, 3 * -4) = -4`, `best = 3`
  - It returns `3`, completely missing the full subarray `[-2, 3, -4]` whose product is `(-2) * 3 * (-4) = 24`. Dropping the running minimum `-6` at index `1` destroyed the winning continuation.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** At index `i`, the best (or worst) product of a subarray ending at `i` can come from only three places:
  1. Starting a brand-new subarray at `nums[i]` (which automatically recovers after a `0` or a worse prefix).
  2. Extending the previous maximum product (`nums[i] * high`).
  3. Extending the previous minimum product (`nums[i] * low`) — crucial when `nums[i] < 0`.
- **State / Invariant:** After processing index `i`:
  - `high` = maximum product of any nonempty subarray **ending exactly at** `i`.
  - `low` = minimum product of any nonempty subarray **ending exactly at** `i`.
  - `best` = maximum product of any nonempty subarray ending at **any** index `0..i`.
- **Transition / Progression:** Moving left-to-right from `i = 1` to `n - 1`, compute `from_low = value * low` and `from_high = value * high` simultaneously from step `i - 1`, then set `low` and `high` to the `min` and `max` of `{value, from_low, from_high}`, and update `best = max(best, high)`.
  - Notice how `0` needs zero special-case branching: when `value == 0`, both `from_low` and `from_high` become `0`, resetting `low = high = 0`; on the next element `next_val`, choosing `next_val` itself cleanly starts a fresh subarray.

---

## 6. Visual Dry Run
Tracing Example 1: `nums = [2, 3, -2, 4]`

```text
Index | val | prev (low, high) | candidates: (val, val*low, val*high) | new low | new high | best
------+-----+------------------+--------------------------------------+---------+----------+-----
  0   |  2  | (init)           | —                                    |    2    |     2    |  2
  1   |  3  | (2, 2)           | (3, 6, 6)                            |    3    |     6    |  6
  2   | -2  | (3, 6)           | (-2, -6, -12)                        |  -12    |    -2    |  6
  3   |  4  | (-12, -2)        | (4, -48, -8)                         |  -48    |     4    |  6
```

- **Key decision at `i = 2` (`val = -2`):** `high` drops to `-2` (restarting at `-2` beats `-6` and `-12`), while `low` captures `-12` (extending `high = 6` through `-2`).
- **Why `low = -48` at `i = 3` matters:** Even though `high` restarts at `4` and `best` stays `6`, keeping `low = -48` preserves `[2, 3, -2, 4]`. If a `-1` arrived at `i = 4`, `val * low = (-1) * (-48) = 48` would immediately become the new `high` and `best`!

---

## 7. Implementation Blueprint
1. **Initialize:** Seed `low`, `high`, and `best` all to `nums[0]`.
2. **Main loop:** Iterate `index` from `1` to `len(nums) - 1`, reading `value = nums[index]`.
3. **Update / Transition:**
   - Precompute both products using the previous step's state: `from_low = value * low` and `from_high = value * high`.
   - Set `low` to the minimum of `value`, `from_low`, and `from_high`.
   - Set `high` to the maximum of `value`, `from_low`, and `from_high`.
   - Update `best` to the maximum of `best` and `high`.
4. **Finalize:** Return `best`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single negative element (`[-3]` → `-3`): initializing `best = 0` would wrongly return `0`; always seed with `nums[0]`.
  - Contains zero with only negatives (`[-2, 0, -1]` → `0`): at `0`, `high` becomes `0` and raises `best` from `-2` to `0`; at `-1`, `high` becomes `-1`, so `best` stays `0`.
  - All negatives of even vs. odd length (`[-2, -3]` → `6`, `[-2, -3, -4]` → `12`): dual extremes handle both automatically.
- **Implementation traps:**
  - **Overwriting `low` before computing `high`:** Writing `low = min(value, value * low, value * high)` and then using the *new* `low` inside `high = max(...)` corrupts the transition. Always snapshot `from_low` and `from_high` first (or use simultaneous tuple assignment).
  - **Returning `high` instead of `best`:** `high` only reflects subarrays ending at `n - 1`; the winning subarray may end earlier (as in `[2, 3, -2, 4]`).
  - **Dropping `value` from the `min`/`max` candidates:** Without `value` itself as a third candidate, you can never restart a subarray after encountering `0` or a negative prefix.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `53. Maximum Subarray` | `run 53` | Same ending-at-`i` Kadane DP, but addition is monotonic so only a running max is needed. |
| `918. Maximum Sum Circular Subarray` | Not in repo | Also tracks both running max and running min in one pass, here to find wrap-around subarrays via `total - min_subarray`. |
| `238. Product of Array Except Self` | `run 238` | Prefix/suffix product reasoning with zeros and negatives, but over all other indices rather than a contiguous slice. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does tracking only the running maximum (standard Kadane's algorithm) fail for products, and what minimal array breaks it?
2. What are the three candidate values compared when updating `low` and `high` at index `i`, and why must both products be computed before overwriting either variable?
3. How does the recurrence behave when `nums[i] == 0` without needing an explicit `if value == 0` branch?

</details>
