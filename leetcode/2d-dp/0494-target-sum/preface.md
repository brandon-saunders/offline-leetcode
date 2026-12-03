# Preface: 494. Target Sum

> **Topic:** `2d-dp` · **Difficulty:** Medium · **Core Pattern:** Algebraic Reduction to 0/1 Subset-Sum Counting DP

---

## 1. Prerequisites & Core Concepts
### 0/1 Knapsack (Subset-Sum Counting) DP
- **What it is:** A dynamic programming pattern for counting how many subsets of an array sum to a target value when each element can be chosen **at most once** (either included or excluded).
- **How it works:** Instead of keeping a full 2D table `dp[i][t]` (ways using the first `i` elements to reach sum `t`), we compress to a single 1D array `ways[t]`. Because row `i` only depends on `dp[i - 1][t]` and `dp[i - 1][t - value]`, updating `t` **backward** from `goal` down to `value` ensures `ways[t - value]` still holds the previous row's value and never reuses the current element twice.
- **Key operations & costs:**
  - Outer loop over `n` elements × inner loop over `goal <= S` subtotals: `O(n · S)` time (where `S = sum(nums)`)
  - Single 1D DP array of length `goal + 1`: `O(S)` space
- **Python toolkit:**
```python
from functools import cache  # Optional: memoizes top-down dfs(idx, total) directly
```
  - The optimal 1D bottom-up solution uses only Python built-ins: `sum(nums)`, `abs(target)`, list allocation `[0] * (goal + 1)`, and backward iteration `range(goal, value - 1, -1)`.
  - Notice `range(goal, value - 1, -1)` includes `value` itself (stopping right before `value - 1`), which is crucial when `value == 0` so `subtotal = 0` is still updated.

---

## 2. Problem Reframing
- **In plain English:** You are given an array of non-negative integers and must put either a `+` or `-` sign in front of every element. Count how many distinct sign assignments make the whole expression evaluate to `target`.
- **Input → Output:** An integer array `nums` (`0 <= nums[i] <= 1000`, `sum(nums) <= 1000`) and an integer `target` (`-1000 <= target <= 1000`) → a non-negative integer count of valid sign assignments (`0` if impossible).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Assign either `+` or `-` to every position" | Binary partition of `nums` into a positive subset `P` and a negative subset `N` — classic 0/1 subset structure. |
| "how many distinct sign assignments" | Counting DP (`+=`) rather than optimization (`min`/`max`) or reachability (`or`). |
| `1 <= len(nums) <= 20` and `0 <= sum(nums) <= 1000` | `n · S <= 20,000` operations — pseudo-polynomial subset-sum DP is blazingly fast, whereas `2²⁰ ≈ 10⁶` brute force is much slower and doesn't scale. |

**What this rules out:**
- **Unbounded knapsack (forward inner loop):** Every array position is assigned a sign *once*, so elements cannot be reused multiple times.
- **Two-pointer / sliding window:** Chosen elements need not be contiguous, and we need the exact count of all valid subsets.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** (a) Recursively try `+nums[i]` and `-nums[i]` at every index without caching, or (b) after reducing to 1D subset-sum DP, iterate `subtotal` **forward** from `value` to `goal`.
- **Counterexample / Bottleneck:**
  - **Unmemoized recursion** explores `O(2ⁿ)` branches (`2²⁰ = 1,048,576` calls even when `nums` is all `1`s and only `21` distinct sums exist per level).
  - **Forward 1D loop fails** on `nums = [1, 2], target = 1` (`total = 3`, `goal = 2`):
    - True answer: `1` way (`-1 + 2 = 1`, i.e. positive subset `{2}`).
    - Forward loop on `value = 1`: `ways[1] += ways[0]` (`1`), then `ways[2] += ways[1]` (`1` — illegally uses the single `1` twice!). Next on `value = 2`: `ways[2] += ways[0]` → `2` (WRONG!).

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Splitting `nums` into `+` elements (sum $P$) and `-` elements (sum $N$) gives two simple equations, where $S = \sum \text{nums}$:
  $$P + N = S \qquad \text{and} \qquad P - N = \text{target}$$
  Adding them eliminates $N$:
  $$2P = S + \text{target} \implies P = \frac{S + \text{target}}{2}$$
  Every valid sign assignment corresponds 1-to-1 with choosing a subset of indices whose values sum to `goal = (S + target) // 2`!
- **Feasibility guard:** Since $0 \le P \le S$ and $P$ must be an integer, there are `0` solutions whenever `abs(target) > S` or `(S + target)` is odd.
- **State / Invariant:**
  - After processing the first `k` elements of `nums`, `ways[t]` holds the exact number of subsets of `nums[:k]` whose sum equals `t`.
  - Base case: `ways[0] = 1` (one way to pick the empty subset summing to `0`), all other `ways[t] = 0`.
- **Transition / Progression:**
  - For each `value` in `nums`, iterate `subtotal` **downward** from `goal` to `value`:
    `ways[subtotal] += ways[subtotal - value]`.
  - Going downward guarantees `ways[subtotal - value]` reflects the state *before* `value` was added, preserving the 0/1 "at most once" invariant.

---

## 6. Visual Dry Run
Example 1: `nums = [1, 1, 1, 1, 1]`, `target = 3`.

```text
Step 0 — Algebraic reduction:
  total = 5,  abs(3) <= 5 (ok),  (5 + 3) = 8 is even (ok)
  goal  = (5 + 3) // 2 = 4

Init:        ways = [1, 0, 0, 0, 0]   (index = subtotal 0..4)

value = 1 (#1), subtotal 4 -> 1:
  t=4..2 stay 0;  t=1: ways[1] += ways[0] -> 1
             ways = [1, 1, 0, 0, 0]

value = 1 (#2), subtotal 4 -> 1:
  t=2: 0+1=1;  t=1: 1+1=2
             ways = [1, 2, 1, 0, 0]

value = 1 (#3), subtotal 4 -> 1:
  t=3: 0+1=1;  t=2: 1+2=3;  t=1: 2+1=3
             ways = [1, 3, 3, 1, 0]

value = 1 (#4), subtotal 4 -> 1:
  t=4: 0+1=1;  t=3: 1+3=4;  t=2: 3+3=6;  t=1: 3+1=4
             ways = [1, 4, 6, 4, 1]

value = 1 (#5), subtotal 4 -> 1:
  t=4: 1+4=5;  t=3: 4+6=10;  t=2: 6+4=10;  t=1: 4+1=5
             ways = [1, 5, 10, 10, 5]

Answer: ways[4] = 5   (choosing 4 of the 5 ones to get '+' leaves 1 to get '-')
```

---

## 7. Implementation Blueprint
1. **Reduce & guard:** Compute `total = sum(nums)`. If `abs(target) > total` or `(total + target) % 2 != 0`, return `0` immediately.
2. **Initialize:** Set `goal = (total + target) // 2`. Create `ways = [0] * (goal + 1)` and set `ways[0] = 1`.
3. **Update (0/1 subset count):** For each `value` in `nums`, loop `subtotal` downward from `goal` to `value` inclusive (`range(goal, value - 1, -1)`), adding `ways[subtotal - value]` into `ways[subtotal]`.
4. **Finalize:** Return `ways[goal]`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - **Zeros in `nums`** (e.g. `nums = [0, 0], target = 0`): Both `+0` and `-0` count as distinct sign assignments, so the answer is `2² = 4`. With `range(goal, value - 1, -1)`, `value = 0` runs `subtotal = 0` and doubles `ways[0]` (`1 → 2 → 4`) automatically!
  - **Negative `target`** (e.g. `nums = [1], target = -1`): `total = 1`, `abs(-1) <= 1`, `goal = (1 + (-1)) // 2 = 0` → `ways = [1]`, inner loop for `value = 1` does not execute (`0 < 1`) → returns `ways[0] = 1`.
  - **Unreachable `target`** (e.g. `target > total`, `target < -total`, or wrong parity): Caught upfront before allocating `ways` (avoiding negative `goal` or out-of-range indices).
- **Implementation traps:**
  - **Forgetting `abs(target) > total`:** Checking only `target > total` lets `target < -total` produce a negative `goal`, crashing `[0] * (goal + 1)`.
  - **Skipping `value == 0` or stopping inner loop at `1`:** Drops the `2×` multiplier that each zero element contributes.
  - **Iterating `subtotal` forward:** Quietly turns 0/1 subset counting into unbounded coin change.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `416. Partition Equal Subset Sum` | `run 416` | Exact same 0/1 subset-sum reduction (`goal = total // 2`) with a backward 1D loop, tracking reachability (`bool`) instead of count (`int`). |
| `518. Coin Change II` | `run 518` | Also counts subset combinations in 1D DP (`ways[t] += ways[t - v]`), but flips the inner loop forward because items have unlimited supply. |
| `377. Combination Sum IV` | Not in repo | Counts ways to sum to a target when element order matters (outer target loop, inner item loop) and reuse is allowed. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. How do the equations $P + N = S$ and $P - N = \text{target}$ turn sign assignment into a subset-sum problem, and what two conditions make the target impossible?
2. Why must the inner loop iterate `subtotal` **backward** from `goal` down to `value` instead of forward?
3. How does the backward 1D loop automatically handle `nums[i] == 0` without a special case?

</details>
