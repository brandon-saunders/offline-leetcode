# Preface: 45. Jump Game II

> **Topic:** `greedy` · **Difficulty:** Medium · **Core Pattern:** Greedy (Implicit BFS Layers)

---

## 1. Prerequisites & Core Concepts

### Greedy Layer Expansion (Implicit BFS on an Array)
- **What it is:** A technique that groups array indices by the minimum number of steps (jumps) required to reach them—just like breadth-first search (BFS) levels—without allocating a queue or visited set.
- **How it works:** Because jumping from index `i` lets you land on *any* index in `[i, i + nums[i]]`, the set of indices reachable in `k` jumps always forms a contiguous prefix `[0 .. boundary]`. Scanning the current layer `[prev_boundary + 1 .. boundary]` lets you discover the farthest index `next_boundary` reachable in `k + 1` jumps in a single linear pass.
- **Key operations & costs:**
  - Extend candidate reach for the next layer (`max(next_boundary, i + nums[i])`): $O(1)$
  - Commit to the next jump layer when `i == boundary`: $O(1)$
  - Single left-to-right scan across `0 .. n - 2`: $O(n)$ time, $O(1)$ space
- **Python toolkit:**
  No standard-library imports are needed—this solution uses Python built-ins only (`range`, `len`, `max`, and three integer scalars).
  - Use `range(len(nums) - 1)` to stop one element before the end, because once you arrive at index `n - 1` no further jump is taken.
  - `max(next_boundary, i + nums[i])` cleanly maintains the farthest reach discovered across the active layer without branching.

---

## 2. Problem Reframing
- **In plain English:** Starting at index `0`, each cell tells you the maximum forward distance you can leap. Find the minimum number of leaps required to land on (or pass) the final index.
- **Input → Output:** Given a nonempty integer array `nums` where the last index is guaranteed to be reachable, return a non-negative integer representing the minimum number of jumps to reach index `len(nums) - 1` (`0` if `len(nums) == 1`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "fewest jumps needed to reach the last index" | Shortest-path / minimum-steps objective; think BFS layers or DP. |
| "move forward by any integer distance from `0` through `nums[i]`" | Reachable indices from a layer form a contiguous interval, collapsing BFS queue state into two integer endpoints (`boundary`, `next_boundary`). |
| `1 <= nums.length <= 10^4`, `0 <= nums[i] <= 1000` | $O(n^2)$ DP (up to ~10^7 ops) is sluggish and $O(2^n)$ DFS times out; an $O(n)$ greedy pass with $O(1)$ space is optimal. |
| "The last index is guaranteed to be reachable" | No need to detect unreachable gaps or return a `-1` sentinel (unlike Jump Game I). |

**What this rules out:**
- **Explicit BFS with a queue (`deque`):** Each index can have up to `1000` outgoing edges, leading to $O(n \cdot \max(\text{nums}))$ edge inspections and $O(n)$ memory when implicit interval boundaries do the exact same work in $O(n)$ time and $O(1)$ space.
- **Pure DFS / backtracking:** Exploring every landing spot branches exponentially ($O(2^n)$) and repeats the same suffixes.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either (a) always jump the full distance `nums[i]`, or (b) always jump to the reachable index `j` with the largest value `nums[j]`.
- **Counterexample / Bottleneck:**
  - *Always jumping full distance fails on* `nums = [2, 3, 1, 1, 4]`: jumping from `0 → 2 → 3 → 4` takes `3` jumps, whereas `0 → 1 → 4` takes `2`.
  - *Picking the largest `nums[j]` (ignoring position `j`) fails on* `nums = [3, 3, 1, 2, 0, 1]`: from index `0`, reachable indices are `1` (`nums[1] = 3`, reach `4`), `2` (`nums[2] = 1`, reach `3`), and `3` (`nums[3] = 2`, reach `5`). Choosing `j = 1` because `nums[1] = 3` is largest only reaches up to index `4` (`nums[4] = 0`), forcing `3` jumps (`0 → 1 → 3 → 5`) instead of the optimal `2` (`0 → 3 → 5`).
  - What actually matters is the *combined farthest reach* `j + nums[j]`, evaluated across every index in the current jump layer.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Don't decide *which* index you jumped to until you finish scanning *all* indices reachable with your current jump count. Every index in the current layer is equally "paid for" by `jumps` leaps; scanning the whole layer lets you pick the maximum next-layer reach `i + nums[i]` in hindsight.
- **State / Invariant:**
  - `jumps`: Number of jumps committed so far.
  - `boundary`: Farthest index reachable using at most `jumps` jumps (the right edge of the current BFS layer).
  - `next_boundary`: Farthest index reachable using at most `jumps + 1` jumps among all indices scanned so far (`0 .. i`).
  - **Loop invariant:** Before incrementing `i`, `next_boundary = max(k + nums[k] for 0 <= k <= i)`, and every index `<= boundary` is reachable in at most `jumps` jumps.
- **Transition / Progression:** As `i` moves left-to-right from `0` to `n - 2`, update `next_boundary` with `i + nums[i]`. The instant `i == boundary`, you have exhausted every takeoff spot in the current layer, so you must spend one more jump (`jumps += 1`) and promote `boundary = next_boundary`.

---

## 6. Visual Dry Run
Trace on Example 1: `nums = [2, 3, 1, 1, 4]` (`n = 5`, loop runs for `i = 0, 1, 2, 3`):

```text
Index:   0   1   2   3   4
nums:  [ 2,  3,  1,  1,  4 ]
         ^
Initial: jumps = 0, boundary = 0, next_boundary = 0
```

| Step (`i`) | `nums[i]` | `i + nums[i]` | `next_boundary` | `i == boundary`? | Action / Layer Meaning | `jumps` | `boundary` |
| :---: | :---: | :---: | :---: | :---: | --- | :---: | :---: |
| `0` | `2` | `2` | `2` | Yes (`0 == 0`) | Commit jump 1 → layer 1 covers `[1..2]` | `1` | `2` |
| `1` | `3` | `4` | `4` | No (`1 < 2`) | Scanning layer 1; index `1` can reach `4`! | `1` | `2` |
| `2` | `1` | `3` | `4` | Yes (`2 == 2`) | End of layer 1; commit jump 2 → `[3..4]` | `2` | `4` |
| `3` | `1` | `4` | `4` | No (`3 < 4`) | Scanning layer 2; loop stops before `4` | `2` | `4` |

Final result: `jumps = 2`. Notice that at `i = 1`, we did *not* increment `jumps` immediately—we waited until `i == boundary` (`i = 2`) so every option in layer 1 was considered before spending jump 2.

---

## 7. Implementation Blueprint
1. **Initialize:** Set `jumps = 0`, `boundary = 0`, and `next_boundary = 0`.
2. **Main loop:** Iterate index `i` from `0` through `len(nums) - 2` (exclusive of the last index).
3. **Update / Transition:**
   - Extend `next_boundary` to the maximum of itself and `i + nums[i]`.
   - If `i` has reached `boundary`, increment `jumps` by `1` and set `boundary = next_boundary` to open the next jump layer.
4. **Finalize:** Return `jumps` once the loop completes.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single-element array (`nums = [0]` or `nums = [5]`): `range(len(nums) - 1)` is empty, so the loop executes `0` times and returns `0`—correct since you start at the last index.
  - Zeroes inside the array (`nums = [2, 3, 0, 1, 4]`): At `i = 2`, `i + nums[2] = 2` simply leaves `next_boundary` unchanged (`4`), never stalling because reachability is guaranteed.
  - One giant jump from index `0` (`nums = [10, 1, 1, 1]`): `boundary` jumps to `10` at `i = 0` (`jumps = 1`); `i == boundary` is never true again for `i = 1, 2`, returning `1`.
- **Implementation traps:**
  - **Iterating up to `len(nums) - 1` (off-by-one):** If `boundary` lands *exactly* on `len(nums) - 1` (as in Example 1 where `boundary = 4`), visiting `i = len(nums) - 1` triggers `i == boundary` and adds a phantom extra jump. Always stop at `len(nums) - 2`.
  - **Incrementing `jumps` whenever `next_boundary` improves:** Multiple indices within the same layer can improve `next_boundary`, yet they all share the same single jump. Only increment `jumps` when `i == boundary`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `55. Jump Game` | `run 55` | Same array-reachability setup, but only asks *whether* the end is reachable (`bool`) rather than the minimum jumps; needs only a single `farthest` variable. |
| `763. Partition Labels` | `run 763` | Uses the exact same greedy boundary-expansion template: extend `end = max(end, ...)` during a scan and emit a cut/step whenever `i == end`. |
| `746. Min Cost Climbing Stairs` | `run 746` | Also minimizes cost to reach the end of an array, but variable step costs break the unweighted BFS-layer property and require DP instead of greedy. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. What exact invariant do `boundary` and `next_boundary` maintain during the scan?
2. Why must the loop stop at `len(nums) - 2` instead of `len(nums) - 1`?
3. Why does greedily jumping to the reachable index with the largest `nums[j]` fail, whereas tracking `max(i + nums[i])` across a layer succeeds?

</details>
