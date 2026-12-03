# Preface: 875. Koko Eating Bananas

> **Topic:** `binary-search` · **Difficulty:** Medium · **Core Pattern:** Binary Search on Answer (Feasibility Search)

---

## 1. Prerequisites & Core Concepts
### Binary Search on Answer (Monotonic Feasibility Predicate)
- **What it is:** A general optimization pattern used when you need the **minimum** (or maximum) value `k` that satisfies a constraint, and feasibility is **monotonic**: if speed `k` works, every faster speed `k' > k` also works; if `k` fails, every slower speed `k' < k` also fails.
- **How it works:** Define a bounded answer range `[low, high]` guaranteed to contain the optimum, and write an `O(n)` feasibility check `can_finish(speed)` that computes total hours needed. Binary search finds the first `True` in the conceptual boolean array `[False, ..., False, True, ..., True]`.
- **Key operations & costs:**
  - Search range: `[1, max(piles)]`, size `M = max(piles) <= 10^9` → at most `⌈log2(10^9)⌉ = 30` iterations.
  - Per-probe feasibility scan across `n = len(piles)` piles: `O(n)` time.
  - Total complexity: `O(n log M)` time, `O(1)` extra space.
- **Python toolkit:**
  - Only Python built-ins are needed (`max`, `sum`, integer floor division `//`).
  - **Integer ceiling division idiom:** For positive integers `pile` and `speed`, compute `⌈pile / speed⌉` as `(pile + speed - 1) // speed`. This stays purely in exact integer arithmetic (avoiding floating-point overhead/precision pitfalls of `math.ceil(pile / speed)`).
  - **Generator expression with `sum(...)`:** `sum((pile + speed - 1) // speed for pile in piles)` accumulates total hours in `O(1)` memory.

---

## 2. Problem Reframing
- **In plain English:** You are given piles of bananas and a deadline of `h` hours. Eating at speed `k` bananas/hour takes `⌈pile / k⌉` whole hours per pile (leftover time in an hour is wasted and cannot spill into another pile). Find the smallest integer `k >= 1` such that the sum of hours across all piles is `<= h`.
- **Input → Output:** Given `piles: list[int]` and integer `h >= len(piles)`, return the minimum positive integer eating speed `k` that finishes all piles within `h` hours. Because `h >= len(piles)`, speed `k = max(piles)` always finishes in `len(piles) <= h` hours, so an answer always exists.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Return the **minimum speed** that finishes all bananas within the deadline" | "Minimize `x` such that `feasible(x)` is true" is the canonical **binary search on answer** phrasing. |
| `1 <= piles[i] <= 10^9` and `1 <= len(piles) <= 10^4` | Linearly testing speeds up to `10^9` is impossible (`10^13` ops), while `O(n log M)` is ~`3 * 10^5` ops — comfortably instant. |
| `len(piles) <= h <= 10^9` | Guarantees `high = max(piles)` is always feasible (1 hour per pile) and `low = 1` is the absolute minimum positive speed. |
| Faster speed can never increase required hours | Monotonicity (`hours(k)` is non-increasing in `k`) makes binary search mathematically sound. |

**What this rules out:**
- **Direct average formula `⌈sum(piles) / h⌉`:** Fails because Koko cannot combine leftover capacity from one pile into another pile in the same hour.
- **Dynamic programming / greedy hour allocation:** `h` can be up to `10^9`, so iterating over hours or building DP states indexed by `h` is completely infeasible.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (1 — Average-rate shortcut):** Compute `ceil(sum(piles) / h)` thinking total bananas divided by total hours gives the minimum speed.
  - **Counterexample:** `piles = [1, 1, 10], h = 3`. Total bananas = `12`, so `ceil(12 / 3) = 4`. At speed `k = 4`, the piles take `1 + 1 + 3 = 5 > 3` hours! Because each pile takes at least 1 full hour, the first two piles burn 2 hours, leaving only 1 hour for the pile of 10 — the true answer is `10`.
- **First instinct (2 — Linear scan over speeds):** Test `k = 1, 2, 3, ...` until `total_hours(k) <= h`.
  - **Bottleneck:** With `piles = [10^9]` and `h = 1`, testing speeds from `1` to `10^9` takes `10^9` iterations (and up to `10^13` with `10^4` piles) — guaranteed Time Limit Exceeded.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** You cannot easily solve for `k` algebraically because of the nonlinear sum of ceilings `Σ ⌈piles[i] / k⌉ <= h`. Instead, **guess `k` and verify** in `O(n)` time. Since increasing `k` only lowers (or maintains) the total hours needed, the feasibility answers across `k = 1..max(piles)` form a monotone `F, F, ..., F, T, T, ..., T` sequence, and binary search locates the first `T`.
- **State / Invariant:**
  - `[low, high]` is a closed interval of candidate speeds with invariant:
    - Every speed `< low` is proven **infeasible** (`hours > h`).
    - Speed `high` is proven **feasible** (`hours <= h`).
  - Initially `low = 1` (no speed `< 1` is valid) and `high = max(piles)` (takes `len(piles) <= h` hours, so guaranteed feasible).
- **Transition / Progression:**
  - Pick `speed = (low + high) // 2` (strictly `< high` whenever `low < high`).
  - Compute `hours = sum((pile + speed - 1) // speed for pile in piles)`.
  - If `hours <= h`: `speed` works, so the minimum feasible speed is `<= speed` → set `high = speed`.
  - Else (`hours > h`): `speed` is too slow, so the answer is strictly `> speed` → set `low = speed + 1`.
  - The interval shrinks strictly every iteration until `low == high`, which is the exact minimum feasible speed.

---

## 6. Visual Dry Run
Input: `piles = [3, 6, 7, 11]`, `h = 8` (initial `low = 1`, `high = max(piles) = 11`).

```text
Iter | [low, high] | speed | Per-pile hours: ceil(p/speed) | total | vs h=8 | Update
-----+-------------+-------+-------------------------------+-------+--------+-----------
  1  | [ 1, 11]    |   6   | [1, 1, 2, 2]                  |   6   | <= 8   | high = 6
  2  | [ 1,  6]    |   3   | [1, 2, 3, 4]                  |  10   |  > 8   | low  = 4
  3  | [ 4,  6]    |   5   | [1, 2, 2, 3]                  |   8   | <= 8   | high = 5
  4  | [ 4,  5]    |   4   | [1, 2, 2, 3]                  |   8   | <= 8   | high = 4

Loop ends: low == high == 4 -> Return 4.
```

Notice iteration 3 (`speed = 5`, `hours = 8`): hitting `hours == h` does **not** mean `5` is minimal — `speed = 4` also finishes in `8` hours! Keeping `high = speed` and continuing until `low == high` finds the true minimum `4`.

---

## 7. Implementation Blueprint
1. **Initialize:** Set `low = 1` and `high = max(piles)`.
2. **Main loop:** Loop while `low < high`.
3. **Update / Transition:**
   - Compute midpoint `speed = (low + high) // 2`.
   - Compute `hours` by summing integer ceiling `(pile + speed - 1) // speed` across all `pile` in `piles`.
   - If `hours <= h`, set `high = speed` (keep `speed` as a valid upper bound).
   - Otherwise, set `low = speed + 1` (discard `speed` and all slower speeds).
4. **Finalize:** When `low == high`, return `low`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `h == len(piles)` (Example 2): Every pile must finish in 1 hour, so the answer is `max(piles)`.
  - `h >= sum(piles)`: Speed `1` is already fast enough, so binary search converges all the way down to `low = 1`.
  - Single massive pile (`piles = [10^9], h = 1` or `h = 2`): Answer is `10^9` or `5 * 10^8`; tests integer ceiling division and loop termination without overflow or float inaccuracy.
- **Implementation traps:**
  - **Starting `low = 0`:** Causes `ZeroDivisionError` when `speed` reaches `0` (e.g., `[1], h = 1`). Minimum valid speed is always `1`.
  - **Stopping early when `hours == h`:** Multiple speeds can produce the exact same total hours (as seen with `speed = 5` and `speed = 4` above); always continue until `low == high`.
  - **Setting `high = speed - 1` on `hours <= h`:** Risks discarding the exact optimal speed.
  - **Using floor division `pile // speed` instead of ceiling:** Undercounts partial hours whenever `pile` is not a multiple of `speed`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `1482. Minimum Number of Days to Make m Bouquets` | Not in repo | Identical binary-search-on-answer template (`while low < high`), swapping the ceiling-sum check for an `O(n)` consecutive-run bouquet count plus an impossibility guard. |
| `410. Split Array Largest Sum` | Not in repo | Binary search on minimum feasible capacity/limit with an `O(n)` greedy partition check instead of an independent per-element hour sum. |
| `668. Kth Smallest Number in Multiplication Table` | Not in repo | Same lower-bound value-space binary search, where the feasibility predicate counts table entries `<= value` rather than hours `<= h`. |
| `704. Binary Search` | `run 704` | Foundational index-based binary search; Koko generalizes the same halving principle from searching an explicit array to searching an implicit answer space. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is `[1, max(piles)]` guaranteed to contain the optimal eating speed, and why can't `low` start at `0`?
2. How do you compute `⌈pile / speed⌉` using integer arithmetic only, and why shouldn't you return early as soon as `hours == h`?
3. Give a small counterexample showing why `⌈sum(piles) / h⌉` is not always a valid answer.

</details>
