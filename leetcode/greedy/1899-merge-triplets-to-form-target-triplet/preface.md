# Preface: 1899. Merge Triplets to Form Target Triplet

> **Topic:** `greedy` · **Difficulty:** Medium · **Core Pattern:** Feasibility Filtering & Coordinate-Wise Maximum

---

## 1. Prerequisites & Core Concepts

### Monotonicity of Coordinate-Wise Maximum
- **What it is:** The merge operation replaces `[a2, b2, c2]` with `[max(a1, a2), max(b1, b2), max(c1, c2)]`.
- **How it works:** The `max` operator has four algebraic properties that completely collapse this problem:
  1. **Monotonic (non-decreasing):** Merging can *never* shrink any coordinate. Once a coordinate exceeds `target[k]`, it can never be brought back down.
  2. **Associative & Commutative:** The order in which you merge a subset of triplets does not matter — any merge tree over a subset `S` produces the exact same coordinate-wise maximum over `S`.
  3. **Idempotent (`max(x, x) = x`):** Merging extra safe triplets (whose coordinates are all `<= target`) can never harm you — it can only keep coordinates equal or push them closer to `target`.
- **Key operations & costs:**
  - Filter and merge each 3-element triplet: `O(1)` time per triplet.
  - Single pass over `n` triplets: `O(n)` time, `O(1)` auxiliary space.
- **Python toolkit:** Uses Python built-ins only (`list`, `max`, coordinate comparisons, list equality `==`).
  - `best = [0, 0, 0]` works as a clean identity sentinel because every valid input coordinate is at least `1`.
  - Direct list comparison `best == target` checks all 3 coordinates in `O(1)` time.

---

## 2. Problem Reframing
- **In plain English:** You are given a list of 3-number triplets and a desired `target` triplet. You may repeatedly combine any two triplets into their element-by-element maximum. Decide whether there exists *some* non-empty subset of triplets whose combined element-by-element maximum equals `target`.
- **Input → Output:** Given `triplets: list[list[int]]` (`1 <= len(triplets) <= 10^5`, each length 3) and `target: list[int]` (length 3), with all values in `[1, 1000]`, return `True` if `target` can be formed in zero or more merges, or `False` otherwise.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "replaces with the coordinate-wise maximum" | Monotonic operation → overshooting any coordinate is irreversible, so disqualifying "poisoned" triplets is 100% lossless. |
| "after any number of operations (including zero)" | We do not need to minimize merge count or track merge order — only check reachability of `target`. |
| `1 <= triplets.length <= 10^5` | Rules out `O(n^2)` pairwise merging or subset search; calls for an `O(n)` single pass. |
| Fixed width `3` (`triplets[i].length == 3`) | Per-triplet work is constant `O(1)`, and the running state fits in a 3-element array (`O(1)` space). |

**What this rules out:**
- **BFS / Graph Search over Merge States:** Treating triplets as nodes and simulating merge sequences explores an exponential number of intermediate triplets.
- **Sorting / Binary Search:** No ordering among triplets is needed because coordinate-wise `max` is commutative — every safe triplet can simply be folded in one linear pass.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (independent coordinate check):** Check whether `target[0]` appears in column 0 of *some* triplet, `target[1]` in column 1 of *some* triplet, and `target[2]` in column 2 of *some* triplet.
- **Counterexample:** `triplets = [[2, 9, 1], [1, 7, 1], [1, 1, 5]]`, `target = [2, 7, 5]`
  - All three target values appear in their respective columns (`2` in triplet 0, `7` in triplet 1, `5` in triplet 2).
  - Yet merging triplet 0 (`[2, 9, 1]`) immediately sets coordinate 1 to `9 > 7`, making `[2, 7, 5]` unreachable!
  - After discarding the poisoned triplet `[2, 9, 1]`, the remaining safe triplets merge to `[1, 7, 5] != [2, 7, 5]` → `False`.
- **Second instinct (subset search / pairwise simulation):** Try choosing which safe triplets to merge.
- **Bottleneck:** Exponential `O(2^n)` or `O(n^2)` time — completely unnecessary because merging *all* safe triplets at once is guaranteed to match `target` if and only if *any* subset does.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Classify every triplet into two buckets:
  - **Poisoned (ineligible):** Has `t[k] > target[k]` for at least one `k in {0, 1, 2}`. It can *never* be part of any valid merge sequence because `max` can never reduce `t[k]` back down to `target[k]`.
  - **Safe (eligible):** Satisfies `t[k] <= target[k]` for all `k in {0, 1, 2}`. Merging any combination of safe triplets can *never* exceed `target` in any coordinate.
  Therefore, if *some* subset of safe triplets merges to `target`, then merging **all** safe triplets together also merges to `target` (extra safe triplets can only contribute values `<= target[k]`, which never disturb a coordinate already equal to `target[k]`).
- **State / Invariant:**
  - `best = [b0, b1, b2]`: The coordinate-wise maximum of all safe triplets scanned so far.
  - **Guarantee:** At every step, `0 <= best[k] <= target[k]` for all `k in {0, 1, 2}`.
- **Transition / Progression:**
  - For each `triplet` in `triplets`:
    - If any coordinate strictly exceeds `target`, skip it.
    - Otherwise, update `best[k] = max(best[k], triplet[k])` for `k = 0, 1, 2`.
  - At the end, `best == target` holds if and only if each coordinate `k` reached `target[k]` via at least one safe triplet (which could be the same triplet for multiple coordinates, covering the zero-operations case automatically).

---

## 6. Visual Dry Run
Input: `triplets = [[2, 5, 3], [1, 8, 4], [1, 7, 5]]`, `target = [2, 7, 5]`

Initial state: `best = [0, 0, 0]`

```text
idx  triplet     Check <= [2, 7, 5]          Decision   Updated best
---  ----------  --------------------------  ---------  -------------
 0   [2, 5, 3]   2<=2, 5<=7, 3<=5  (All OK)  Merge      [2, 5, 3]
 1   [1, 8, 4]   1<=2, 8>7  (Overshoot!)     SKIP       [2, 5, 3]   <- poisoned!
 2   [1, 7, 5]   1<=2, 7<=7, 5<=5  (All OK)  Merge      [2, 7, 5]
```

After scanning all triplets: `best == [2, 7, 5] == target` → return `True`.
*(Concrete operation realized: merge triplet 0 `[2, 5, 3]` into triplet 2 `[1, 7, 5]` → `[2, 7, 5]`.)*

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Create a 3-element array `best = [0, 0, 0]` (safe sentinel since all coordinates are `>= 1`).
2. **Main loop:**
   - Iterate through every `triplet` in `triplets`.
   - If `triplet[0] > target[0]` or `triplet[1] > target[1]` or `triplet[2] > target[2]`, skip this triplet immediately.
3. **Update / Transition:**
   - For each coordinate `i` in `0, 1, 2`, set `best[i] = max(best[i], triplet[i])`.
4. **Finalize:**
   - Return whether `best == target`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single triplet (`len(triplets) == 1`): Zero operations are allowed. If `triplets[0] == target`, it passes the filter and sets `best = target` → `True`; otherwise either it is skipped (`best = [0, 0, 0]`) or at least one coordinate stays strictly `< target[k]` → `False`.
  - No eligible triplets at all (every triplet overshoots at least one coordinate): `best` remains `[0, 0, 0]`, and since `target[k] >= 1`, `best == target` cleanly returns `False`.
  - Duplicate safe triplets: Merging duplicates is idempotent (`max(x, x) = x`) and does not affect correctness.
  - Early exit option: If `best == target` mid-loop, you can optionally `return True` early (the result can never overshoot afterward).
- **Implementation traps:**
  - **Checking `>=` instead of `>` when filtering:** A triplet with `triplet[k] == target[k]` is *valid* (and needed!) — only strictly greater (`>`) disqualifies a triplet.
  - **Checking each coordinate before rejecting the triplet:** Never update `best[0]` if `triplet[1] > target[1]`! Always validate all 3 coordinates first before merging *any* coordinate of that triplet into `best`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `55. Jump Game` | `run 55` | Same single-pass greedy feasibility check using a running maximum without searching explicit paths. |
| `134. Gas Station` | `run 134` | Another `O(n)` greedy feasibility problem that rules out impossible choices in one sweep instead of simulating all combinations. |
| `916. Word Subsets` | Not in repo | Also collapses a set of multi-coordinate requirements into a single coordinate-wise maximum vector before checking feasibility. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is it safe to discard any triplet that exceeds `target` in even a single coordinate?
2. Why does merging *all* non-exceeding triplets together work, rather than having to carefully select a specific subset of them?
3. Give a minimal example where every coordinate of `target` appears in `triplets`, yet the answer is `False`.

</details>
