# Preface: 42. Trapping Rain Water

> **Topic:** `two-pointers` · **Difficulty:** Hard · **Core Pattern:** Opposite-Ends Two Pointers with Running Boundary Maxima

---

## 1. Prerequisites & Core Concepts

### Prefix & Suffix Maxima (The Conceptual Foundation)
- **What it is:** For every position `i`, precomputing the tallest bar at or to its left (`left_max[i]`) and at or to its right (`right_max[i]`).
- **How it works:** Water above bar `i` settles to the height of the shorter of its two enclosing walls—`min(left_max[i], right_max[i])`—so the trapped volume at column `i` is `min(left_max[i], right_max[i]) - height[i]`.
- **Key operations & costs:** Three $O(n)$ linear passes; $O(n)$ time and $O(n)$ extra space.

### Opposite-Ends Two Pointers (Space-Optimized)
- **What it is:** Replacing the `left_max` and `right_max` arrays with two inward pointers (`left`, `right`) and two scalar running maxima (`left_wall`, `right_wall`).
- **How it works:** At any moment, you don't need *both* true maxima for a column—you only need to know which side is the smaller (bottleneck) wall. Whichever of `left_wall` and `right_wall` is smaller is guaranteed to bound the water level on its side, regardless of how tall unseen bars in the middle might be!
- **Key operations & costs:**
  - Compare `left_wall <= right_wall` — $O(1)$
  - Update running wall `max(wall, height[idx])` and accumulate `wall - height[idx]` — $O(1)$
  - Advance pointer inward (`left += 1` or `right -= 1`) — $n$ iterations total
  - Overall: $O(n)$ time, $O(1)$ auxiliary space
- **Python toolkit:** No standard-library imports are needed—this problem uses only Python built-ins:
  - `len(height)` for right-end initialization `right = len(height) - 1`.
  - `max(left_wall, height[left])` (and symmetric right update) ensures `wall - height[idx]` is always $\ge 0$ without needing an extra `if` branch.
  - Chained assignment `left_wall = right_wall = volume = 0` for clean scalar setup.

---

## 2. Problem Reframing
- **In plain English:** Given a histogram of unit-width bars of nonnegative heights, compute the total unit squares of rainwater that collect in valleys between taller bars after rain falls across the entire landscape. Water at the outer edges flows off into the abyss.
- **Input → Output:** `height: list[int]` (`1 <= len(height) <= 2 * 10^4`, `height[i] >= 0`) → nonnegative integer total trapped water volume (returns `0` if bars are strictly monotonic, flat, or fewer than 3 bars).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| Total water summed across *every* unit-width column | Decompose the global total into per-column contributions: $\sum_i (\min(\text{left\_max}_i, \text{right\_max}_i) - h_i)$ |
| `1 <= n <= 2 * 10^4` | $O(n^2)$ per-bar left/right scans ($\approx 4 \times 10^8$ ops) risk TLE; aim for $O(n)$ time |
| Each column depends only on the *minimum* of its prefix max and suffix max | Because `min(A, B)` is dictated by the smaller argument, opposite-ends pointers can settle the smaller-wall side in $O(1)$ space |
| Nonnegative heights (`0 <= height[i] <= 10^5`) | Initializing `left_wall = right_wall = 0` is always a valid lower bound |

**What this rules out:**
- **Choosing just two walls (*Container With Most Water*):** Interior bars displace water and subdivide basins—you cannot multiply width by endpoint height.
- **Simple local-valley detection (comparing only immediate neighbors `i - 1` and `i + 1`):** A wide basin can have flat bottoms or smaller sub-peaks inside two much taller distant walls.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either (a) for each index `i`, scan left and right to find `max(height[:i+1])` and `max(height[i:])`, or (b) try to find "next taller bar" naively left-to-right and stop if no taller bar appears to the right.
- **Counterexample / Bottleneck:**
  - **Per-bar scanning:** Takes $O(n^2)$ time (and $O(n)$ space per slice in Python), doing $\approx 2 \times 10^8$ comparisons at $n = 2 \times 10^4$.
  - **Greedy left-to-right "wait for a bar $\ge$ current left wall" fails:** Take `height = [5, 1, 3]`. Starting at `5`, no bar to the right ever reaches `5`, so a naive forward scan never closes the basin—missing the `2` units of water trapped above `1` by the shorter right wall `3`!

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Focus on the per-column formula:
  $$\text{water}[i] = \min(\text{true\_left\_max}[i],\, \text{true\_right\_max}[i]) - \text{height}[i]$$
  Suppose `left_wall = max(height[0..left-1])` and `right_wall = max(height[right+1..n-1])`, and currently `left_wall <= right_wall`. What can happen at `left`?
  1. If `height[left] >= left_wall`, then `height[left]` is a new prefix record, so `true_left_max[left] == height[left]` and column `left` traps `0` water. Updating `left_wall = height[left]` gives `left_wall - height[left] = 0`.
  2. If `height[left] < left_wall`, then `true_left_max[left] = left_wall`. Meanwhile, `true_right_max[left] >= right_wall >= left_wall` (any unseen taller bar in `[left..right]` can only make `true_right_max[left]` *even larger*!). Thus `min(true_left_max[left], true_right_max[left])` is **guaranteed** to equal `left_wall`, and column `left` traps `left_wall - height[left]`!
  The symmetric proof holds when `right_wall < left_wall` for column `right`.
- **State / Invariant:**
  - `left_wall` is the maximum bar height strictly to the left of `left` (or `0` when `left == 0`).
  - `right_wall` is the maximum bar height strictly to the right of `right` (or `0` when `right == n - 1`).
  - `volume` equals the exact total trapped water across all already-processed indices `[0..left-1]` and `[right+1..n-1]`.
- **Transition / Progression:** Each step resolves whichever endpoint sits beside the smaller known wall, updates that wall, adds `wall - height[idx]` to `volume`, and moves that pointer inward by 1 until `left > right`.

---

## 6. Visual Dry Run
Example 1: `height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]` (indices `0` to `11`)

```text
Step | L (h)  | R (h)  | LW | RW | Branch    | Updated Wall | +Water | Total | Next
-----+--------+--------+----+----+-----------+--------------+--------+-------+--------
  1  | 0 (0)  | 11 (1) |  0 |  0 | LW <= RW  | LW = 0       |   +0   |   0   | L = 1
  2  | 1 (1)  | 11 (1) |  0 |  0 | LW <= RW  | LW = 1       |   +0   |   0   | L = 2
  3  | 2 (0)  | 11 (1) |  1 |  0 | LW >  RW  | RW = 1       |   +0   |   0   | R = 10
  4  | 2 (0)  | 10 (2) |  1 |  1 | LW <= RW  | LW = 1       |   +1   |   1   | L = 3  <-- idx 2
  5  | 3 (2)  | 10 (2) |  1 |  1 | LW <= RW  | LW = 2       |   +0   |   1   | L = 4
  6  | 4 (1)  | 10 (2) |  2 |  1 | LW >  RW  | RW = 2       |   +0   |   1   | R = 9
  7  | 4 (1)  |  9 (1) |  2 |  2 | LW <= RW  | LW = 2       |   +1   |   2   | L = 5  <-- idx 4
  8  | 5 (0)  |  9 (1) |  2 |  2 | LW <= RW  | LW = 2       |   +2   |   4   | L = 6  <-- idx 5
  9  | 6 (1)  |  9 (1) |  2 |  2 | LW <= RW  | LW = 2       |   +1   |   5   | L = 7  <-- idx 6
 10  | 7 (3)  |  9 (1) |  2 |  2 | LW <= RW  | LW = 3       |   +0   |   5   | L = 8
 11  | 8 (2)  |  9 (1) |  3 |  2 | LW >  RW  | RW = 2       |   +1   |   6   | R = 8  <-- idx 9
 12  | 8 (2)  |  8 (2) |  3 |  2 | LW >  RW  | RW = 2       |   +0   |   6   | R = 7 (stop)
```

Key decision at **Step 11**: `LW = 3 > RW = 2`, so we switch to processing the right side (`R = 9`, height `1`). Even without knowing what lies at index `8`, we know there is a wall of height `3` somewhere to the left, so `RW = 2` is guaranteed to cap the water at index `9` (`2 - 1 = 1`). Final total = `6`.

---

## 7. Implementation Blueprint
1. **Initialize:** Set `left = 0`, `right = len(height) - 1`, `left_wall = 0`, `right_wall = 0`, and `volume = 0`.
2. **Main loop:** Continue while `left <= right` (every single bar, including the final meeting index, must be processed once).
3. **Update / Transition:**
   - If `left_wall <= right_wall`:
     - Update `left_wall = max(left_wall, height[left])`.
     - Add `left_wall - height[left]` to `volume`.
     - Increment `left`.
   - Else (`right_wall < left_wall`):
     - Update `right_wall = max(right_wall, height[right])`.
     - Add `right_wall - height[right]` to `volume`.
     - Decrement `right`.
4. **Finalize:** Return `volume`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Length 1 or 2 (e.g., `[5]` or `[4, 2]`): loop processes each bar, walls never enclose a valley, returns `0`.
  - Monotonically increasing (`[1, 2, 3, 4]`), decreasing (`[4, 3, 2, 1]`), or all zeros (`[0, 0, 0]`): returns `0`.
  - Tall walls at both ends (`[4, 2, 0, 3, 2, 5]`): the final meeting index `left == right == 4` holds height `2` under walls `4` and `5`, trapping `2` units of water (total `9`).
- **Implementation traps:**
  - **Using `while left < right:` instead of `while left <= right:`:** With `left_wall` and `right_wall` initialized to `0` (representing walls *outside* `[left, right]`), stopping at `left == right` skips the last unprocessed column! On `[4, 2, 0, 3, 2, 5]`, `left < right` stops at index `4` and returns `7` instead of `9`.
  - **Adding water *before* updating the running wall:** Produces negative contributions (`left_wall - height[left] < 0`) whenever `height[left]` is a new peak. Always update `wall = max(wall, height[idx])` first.
  - **Comparing `height[left] <= height[right]` instead of `left_wall <= right_wall`:** Subtle—comparing `height[left] <= height[right]` only works if you *also* update `left_wall`/`right_wall` before deciding, or use a different invariant; sticking consistently to `left_wall <= right_wall` with `while left <= right` keeps the proof and implementation airtight.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `11. Container With Most Water` | `run 11` | Also uses opposite-ends two pointers on `height`, but chooses *one* pair of walls instead of summing water across every column. |
| `84. Largest Rectangle in Histogram` | `run 84` | Another classic elevation-profile problem; uses a monotonic stack to find nearest shorter bars on both sides (Trapping Rain Water also has a monotonic-stack horizontal-layer solution). |
| `238. Product of Array Except Self` | `run 238` | Shares the exact same prefix + suffix accumulation idea (and space-optimization mindset) for combining information from both sides of index `i`. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. When `left_wall <= right_wall`, why can we compute the exact water at `left` without knowing the heights of unseen bars between `left` and `right`?
2. Why does the loop condition `while left <= right` matter when `left_wall` and `right_wall` start at `0`? Give an input where `left < right` returns the wrong answer.
3. Why does updating `left_wall = max(left_wall, height[left])` *before* computing `left_wall - height[left]` guarantee we never add negative water?

</details>
