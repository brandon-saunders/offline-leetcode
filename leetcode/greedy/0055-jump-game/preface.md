# Preface: 55. Jump Game

> **Topic:** `greedy` · **Difficulty:** Medium · **Core Pattern:** Greedy (Farthest Reachable Prefix)

---

## 1. Prerequisites & Core Concepts

### Greedy Reachability Prefix (Interval Coverage)
- **What it is:** A single-pass greedy invariant that tracks the maximum index reachable from *any* previously visited reachable position.
- **How it works:** Because landing at index `i` allows you to jump to *every* integer offset in `[0, nums[i]]`, reachability has no "holes" inside `[0 .. farthest]`: if index `k` can be reached, then every index before `k` is also reachable (simply by shortening the jump that reached or crossed it). Therefore, the entire set of reachable indices discovered so far collapses into a single number `farthest`.
- **Key operations & costs:**
  - Gap check (`i > farthest`): $O(1)$
  - Extend reachable prefix (`farthest = max(farthest, i + distance)`): $O(1)$
  - Single left-to-right scan: $O(n)$ time, $O(1)$ space
- **Python toolkit:**
  No standard-library imports are needed—this solution uses Python built-ins only (`enumerate`, `max`, and one integer scalar `farthest`).
  - `for i, distance in enumerate(nums):` cleanly yields both the current position `i` and its max jump length `nums[i]` without manual indexing.
  - Optional early exit: once `farthest >= len(nums) - 1`, the end is already guaranteed reachable (though finishing the loop is already $O(n)$).

---

## 2. Problem Reframing
- **In plain English:** Starting at index `0`, each cell gives the maximum number of steps forward you can jump from it. Determine whether there exists *any* sequence of valid jumps that reaches the final index.
- **Input → Output:** Given a nonempty non-negative integer array `nums`, return a boolean (`True` if index `len(nums) - 1` is reachable from index `0`, `False` otherwise).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Return whether the last index can be reached" | Decision problem (`bool`)—we don't need the actual path or minimum jump count, only feasibility. |
| "jump forward by any distance up to that value" | Reachable states form a contiguous prefix `[0 .. farthest]` rather than disconnected islands. |
| `1 <= nums.length <= 10^4`, `0 <= nums[i] <= 10^5` | $O(2^n)$ DFS times out and $O(n^2)$ DP risks ~5 × 10^7 inner updates; an $O(n)$ greedy scan is ideal. |
| `nums[i]` can be `0` | Zeroes act as potential traps—you fail if and only if every reachable index before a zero cannot leap past it. |

**What this rules out:**
- **BFS / DFS graph search:** Building or traversing edges `i → i + 1 .. i + nums[i]` visits up to $O(n^2)$ edges when `nums[i]` is large, whereas tracking a single prefix endpoint takes $O(n)$ time and $O(1)$ space.
- **Backward-only "no zeroes" check:** Simply checking `0 not in nums` is wrong because zeroes can be jumped over (e.g., `[2, 0, 1]` → `True`) or placed harmlessly at the last index (`[1, 0]` → `True`).

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Always jump the maximum distance `nums[i]` from your current spot, or run DFS trying every possible jump length.
- **Counterexample / Bottleneck:**
  - *Always jumping the full distance `nums[i]` fails on* `nums = [2, 3, 0, 1, 4]`: jumping from `0` by `2` lands directly on `nums[2] = 0` and gets stuck, even though stepping `0 → 1 → 4` easily reaches the end.
  - *Unmemoized DFS blows up to* $O(2^n)$ on decaying traps like `[20, 19, 18, ..., 1, 0, 1]`, repeatedly re-exploring the same doomed tail from every possible combination of shorter jumps.
  - Even *bottom-up DP* (`reachable[nxt] = True`) degrades to $O(n^2)$ when every element has a large jump distance.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** You never need to commit to a specific landing index. Instead, treat `nums[0..i]` as a growing "frontier" of reachable indices `[0 .. farthest]`. As long as the current index `i` lies inside that frontier (`i <= farthest`), index `i` is reachable and its jump power `i + nums[i]` can expand the frontier even further.
- **State / Invariant:**
  - `farthest`: The maximum index reachable from index `0` using any combination of jumps originating from indices `0 .. i - 1`.
  - **Key invariant:** Every index `k` with `0 <= k <= min(farthest, n - 1)` is reachable from `0`. Conversely, the *first* index `i` where `i > farthest` cannot be reached from any index `< i`, and since all jumps move forward, no later index can help reach `i` either.
- **Transition / Progression:** Walk `i` from `0` to `n - 1`:
  1. Verify reachability: if `i > farthest`, we hit an impassable gap—return `False` immediately.
  2. Expand frontier: `farthest = max(farthest, i + nums[i])`.
  If the scan reaches the end without hitting a gap, index `n - 1` was inside the frontier, so return `True`.

---

## 6. Visual Dry Run
Compare Example 1 (reachable) and Example 2 (blocked by an unreachable gap):

**Example 1:** `nums = [2, 3, 1, 1, 4]` (`farthest = 0`)
```text
i | nums[i] | i > farthest? | i + nums[i] | farthest (after) | Reachable prefix
--+---------+---------------+-------------+------------------+-----------------
0 |    2    | No  (0 <= 0)  |      2      |        2         | [0..2]
1 |    3    | No  (1 <= 2)  |      4      |        4         | [0..4] (covers end!)
2 |    1    | No  (2 <= 4)  |      3      |        4         | [0..4]
3 |    1    | No  (3 <= 4)  |      4      |        4         | [0..4]
4 |    4    | No  (4 <= 4)  |      8      |        8         | [0..4] -> True
```

**Example 2:** `nums = [3, 2, 1, 0, 4]` (`farthest = 0`)
```text
i | nums[i] | i > farthest? | i + nums[i] | farthest (after) | Reachable prefix
--+---------+---------------+-------------+------------------+-----------------
0 |    3    | No  (0 <= 0)  |      3      |        3         | [0..3]
1 |    2    | No  (1 <= 3)  |      3      |        3         | [0..3]
2 |    1    | No  (2 <= 3)  |      3      |        3         | [0..3]
3 |    0    | No  (3 <= 3)  |      3      |        3         | [0..3] (stuck at 0)
4 |    4    | YES (4 >  3)  |      —      |        —         | Gap! Return False
```

At `i = 4` in Example 2, `i > farthest` triggers immediately—meaning none of indices `0, 1, 2, 3` could leap past the `0` at index `3`.

---

## 7. Implementation Blueprint
1. **Initialize:** Set `farthest = 0`.
2. **Main loop:** Iterate over `(i, distance)` for every index and value in `nums` from left to right.
3. **Update / Transition:**
   - First, check if `i > farthest`. If so, index `i` is unreachable—return `False` immediately.
   - Otherwise, update `farthest` to the maximum of `farthest` and `i + distance`.
4. **Finalize:** If the loop completes without returning `False`, every index (including `len(nums) - 1`) is reachable—return `True`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single element with zero jump (`nums = [0]`): At `i = 0`, `0 > 0` is `False`, `farthest` stays `0`, loop ends → returns `True` (you already start at the last index!).
  - Zero at the very start of a multi-element array (`nums = [0, 1]`): At `i = 0`, `farthest = 0`; at `i = 1`, `1 > 0` → returns `False`.
  - Zero at the last index (`nums = [1, 0]`): At `i = 0`, `farthest = 1`; at `i = 1`, `1 <= 1` → returns `True`.
- **Implementation traps:**
  - **Checking `i > farthest` *after* updating `farthest`:** If you update `farthest = max(farthest, i + nums[i])` before checking `i > farthest`, an unreachable index `i` would illegally bootstrap itself into `farthest`! Always check `if i > farthest: return False` *first*.
  - **Checking `nums[i] == 0` and returning `False` immediately:** Fails whenever an earlier index can jump right over that `0` (e.g., `[2, 0, 1]`).
  - **Confusing `nums[i]` with `i + nums[i]`:** `nums[i]` is a relative jump distance, not a destination index; always compare against `i + nums[i]`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `45. Jump Game II` | `run 45` | Direct sequel: reachability is guaranteed, and you must return the *minimum* number of jumps by splitting `farthest` into current `boundary` and `next_boundary`. |
| `763. Partition Labels` | `run 763` | Uses the same running-farthest-index invariant (`farthest = max(farthest, ...)`), cutting a partition whenever the scan catches up to `farthest`. |
| `134. Gas Station` | `run 134` | Another $O(n)$ greedy feasibility scan that tracks a single scalar invariant and detects failure when a running bound is violated. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does the set of reachable indices always form a contiguous prefix `[0 .. farthest]` with no unreachable holes inside it?
2. What bug happens if you update `farthest = max(farthest, i + nums[i])` *before* checking `if i > farthest`?
3. Why does `nums = [0]` return `True` while `nums = [0, 1]` returns `False`?

</details>
