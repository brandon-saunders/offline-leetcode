# Preface: 134. Gas Station

> **Topic:** `greedy` · **Difficulty:** Medium · **Core Pattern:** Greedy Single Pass (Prefix Deficit Reset)

---

## 1. Prerequisites & Core Concepts

### Greedy Prefix-Sum Reset on a Circular Array
- **What it is:** A linear-time elimination technique that discards entire ranges of invalid starting indices in one stroke whenever a running balance drops below zero.
- **How it works:** Define each station's net contribution as `change = gas[i] - cost[i]`. Two mathematical facts collapse the circular search into one linear pass:
  1. **Global feasibility:** A valid circuit exists if and only if $\sum_{i=0}^{n-1} (\text{gas}[i] - \text{cost}[i]) \ge 0$.
  2. **Range elimination:** If you start at `start` with an empty tank and first run negative at station `i`, then *no* station `k` in `[start .. i]` can reach `i + 1`. Why? Because you reached `k` from `start` with a non-negative tank ($\ge 0$); starting fresh at `k` with `0` fuel gives you *at most* as much fuel as before, so you will still run out at or before `i`!
- **Key operations & costs:**
  - Net fuel calculation and running updates (`total += change`, `tank += change`): $O(1)$
  - Reset candidate start when `tank < 0` (`start = i + 1`, `tank = 0`): $O(1)$
  - Single pass over `n` stations: $O(n)$ time, $O(1)$ space
- **Python toolkit:**
  No standard-library imports are needed—this solution uses Python built-ins only (`range`, `len`, and three integer scalars `start`, `tank`, `total`).
  - You can iterate with `for i in range(len(gas)):` (or `for i, (g, c) in enumerate(zip(gas, cost)):`) to pair `gas[i]` and `cost[i]` in $O(1)$ extra space.

---

## 2. Problem Reframing
- **In plain English:** You are given `n` stations arranged in a circle, where station `i` grants `gas[i]` fuel and the leg to the next station burns `cost[i]` fuel. Find the unique starting station from which your fuel tank never dips below `0` during a full clockwise lap, or return `-1` if no full lap is possible.
- **Input → Output:** Given two equal-length non-negative integer arrays `gas` and `cost`, return the 0-based index of the unique valid starting station, or `-1` if none exists.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "finish one full circuit without running out of fuel" | Every cumulative prefix of `gas[i] - cost[i]` starting from `start` must remain `>= 0`. |
| `1 <= n <= 10^5` | Simulating every candidate start takes $O(n^2)$ ($\sim 5 \times 10^9$ steps) and times out; need $O(n)$. |
| "tank has no capacity limit" | Surplus fuel carries over indefinitely without clamping, making net fuel purely additive (`total = sum(gas) - sum(cost)`). |
| "Whenever a valid starting station exists, it is guaranteed to be unique" | Once all failing segments are eliminated, the lone surviving candidate `start` needs no tie-breaking and no second verification pass. |

**What this rules out:**
- **Circular simulation from every station:** $O(n^2)$ worst-case time on inputs where every start survives almost a full lap before failing at the last deficit.
- **Doubling the array + sliding window:** Works in $O(n)$ time, but uses $O(n)$ extra memory (or complex modular wrap logic) when three scalar variables solve it in one non-wrapping pass.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either (a) simulate the full circuit from every station `0 .. n - 1`, or (b) greedily start at the station with the highest `gas[i]` or the largest single-step net gain `gas[i] - cost[i]`.
- **Counterexample / Bottleneck:**
  - *Simulating every start blows up to* $O(n^2)$: take `gas = [1, 1, ..., 1, 0]` and `cost = [1, 1, ..., 1, 1]` of length `n = 10^5`. Station `0` travels `n` legs before failing at `n - 1`; station `1` travels `n - 1` legs; total work is $n(n + 1) / 2 \approx 5 \times 10^9$ steps → TLE.
  - *Starting at the max `gas[i]` or max `gas[i] - cost[i]` fails on* `gas = [4, 0, 3, 0]`, `cost = [0, 5, 1, 1]` (net changes `[+4, -5, +2, -1]`, sum `0`):
    - Station `0` has *both* the largest `gas[0] = 4` and the largest net gain `+4`, yet immediately fails on leg `1` (`4 - 5 = -1`).
    - The unique valid start is station `2`, which builds a cushion across `2 → 3 → 0` (`+2 → +1 → +5`) before crossing the `-5` cliff at station `1` (`5 - 5 = 0`).

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Plot the cumulative net fuel `prefix[i] = sum(gas[0..i] - cost[0..i])`. If `total >= 0`, shifting the starting station to the index *right after the global minimum prefix sum* lifts the entire curve so its lowest point sits at `>= 0`! Every time `tank` drops below `0`, we've just found a new lower cumulative valley, so `i + 1` becomes our new best candidate.
- **State / Invariant:**
  - `total`: Cumulative net fuel across `0 .. i` (`sum(gas[0..i] - cost[0..i])`). Determines whether *any* valid circuit exists.
  - `start`: Current candidate starting index.
  - `tank`: Running fuel accumulated from `start` through `i`.
  - **Loop invariant:**
    1. Every station in `[0 .. start - 1]` has already been proven incapable of completing the circuit.
    2. Starting from `start` keeps the tank `>= 0` at every station in `[start .. i]`.
- **Transition / Progression:** At each station `i`, add `gas[i] - cost[i]` to both `total` and `tank`. If `tank < 0`, every index in `[start .. i]` is eliminated, so jump `start` straight to `i + 1` and reset `tank = 0`.
  - **Why no wrap-around check is needed:** At loop end, if `total >= 0`, `start` survived `[start .. n - 1]` with surplus `S = tank`, and the earlier prefix `[0 .. start - 1]` had net balance `total - S`. Because `start` sits right after the deepest prefix trough, `S` is large enough to cover every intermediate dip inside `[0 .. start - 1]`.

---

## 6. Visual Dry Run
Trace on Example 1: `gas = [1, 2, 3, 4, 5]`, `cost = [3, 4, 5, 1, 2]`:

```text
Index:     0    1    2    3    4
gas:     [ 1,   2,   3,   4,   5 ]
cost:    [ 3,   4,   5,   1,   2 ]
change:   -2   -2   -2   +3   +3
```

| `i` | `change = gas[i] - cost[i]` | `total` | `tank` (before reset) | `tank < 0`? | Action | `start` | `tank` (after) |
| :---: | :---: | :---: | :---: | :---: | --- | :---: | :---: |
| `0` | `-2` | `-2` | `-2` | Yes | Eliminate `[0]`, reset | `1` | `0` |
| `1` | `-2` | `-4` | `-2` | Yes | Eliminate `[1]`, reset | `2` | `0` |
| `2` | `-2` | `-6` | `-2` | Yes | Eliminate `[2]`, reset | `3` | `0` |
| `3` | `+3` | `-3` | `3` | No | Keep candidate `3` | `3` | `3` |
| `4` | `+3` | `0` | `6` | No | Keep candidate `3` | `3` | `6` |

End of loop: `total = 0 >= 0` → return `start = 3`.
(Verification of wrap-around from `3`: `3→4` leaves `3`, `4→0` leaves `6`, `0→1` leaves `4`, `1→2` leaves `2`, `2→3` leaves `0`—never negative!)

---

## 7. Implementation Blueprint
1. **Initialize:** Set `start = 0`, `tank = 0`, and `total = 0`.
2. **Main loop:** Iterate index `i` from `0` through `len(gas) - 1`.
3. **Update / Transition:**
   - Compute `change = gas[i] - cost[i]`.
   - Add `change` to both `total` and `tank`.
   - If `tank < 0`, eliminate `[start .. i]` by setting `start = i + 1` and resetting `tank = 0`.
4. **Finalize:** After the loop, return `start` if `total >= 0`, otherwise return `-1`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single station (`gas = [5], cost = [4]` → `0`; `gas = [2], cost = [2]` → `0`; `gas = [1], cost = [2]` → `-1`): Works cleanly because `total >= 0` allows zero-surplus completion.
  - Exact zero total fuel (`sum(gas) == sum(cost)`): Still valid! Tank ending at `0` after the last leg counts as completing the circuit (`total >= 0`, *not* `total > 0`).
  - Zero-fuel/zero-cost stretches (`gas[i] = cost[i] = 0`): `change = 0` keeps `tank >= 0` and does not falsely trigger a reset.
- **Implementation traps:**
  - **Checking `tank <= 0` instead of `tank < 0`:** Running with `tank == 0` upon arriving at the next station is completely legal! Resetting on `0` erroneously discards valid starts (like `gas = [2], cost = [2]`).
  - **Forgetting to check `total >= 0` at the end:** Even when no solution exists (e.g., `gas = [2, 3, 4], cost = [3, 4, 3]`), `start` will hold some index (like `2`, or even `n` if the last station caused a reset). Always gate the return on `total >= 0`.
  - **Returning `start % n` without checking `total >= 0`:** Masking `start == n` with `% n` would wrongly return `0` on impossible inputs; when `total >= 0`, `start` is mathematically guaranteed to be in `0 .. n - 1` (the last station cannot reset `start` to `n` unless `total < 0`!).

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `53. Maximum Subarray` | `run 53` | Shares the exact same greedy prefix-reset insight: whenever a running sum turns negative, discard the prefix and start fresh at `i + 1`. |
| `918. Maximum Sum Circular Subarray` | Not in repo | Also combines a linear running-sum invariant with circular wrap-around reasoning via the global `total` sum. |
| `55. Jump Game` | `run 55` | Another $O(n)$ greedy feasibility check on an array that eliminates brute-force simulation by tracking a single scalar invariant. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. If starting at `start` first makes `tank < 0` at index `i`, why can we safely skip *every* station between `start + 1` and `i` and jump straight to `i + 1`?
2. Why don't we need a second pass wrapping around from `start` back to `start - 1` once `total >= 0`?
3. Why is `tank < 0` (strictly less than) critical instead of `tank <= 0`, and what happens if `total == 0`?

</details>
