# Preface: 84. Largest Rectangle in Histogram

> **Topic:** `stack` · **Difficulty:** Hard · **Core Pattern:** Monotonic Increasing Stack

---

## 1. Prerequisites & Core Concepts
### Monotonic Increasing Stack
- **What it is:** A stack whose stored values stay strictly increasing from bottom to top; whenever an incoming element would break that order, taller elements are popped and finalized immediately.
- **How it works:** For each bar `h`, the widest rectangle using `h` as its full height stretches from the first shorter bar on its left to the first shorter bar on its right. A monotonic increasing stack finds *both* boundaries in a single pass:
  - **Right boundary:** The first incoming bar shorter than `h` triggers `h`'s pop at index `i`.
  - **Left boundary:** Stored explicitly as `start` in each `(start, height)` tuple—propagated backward whenever a bar pops taller predecessors to its left.
- **Key operations & costs:**
  - Push `(start, height)` onto stack: at most `n` pushes total → `O(n)`
  - Pop `(left, prev_height)` and score area: at most `n` pops total → `O(n)`
  - Overall: `O(n)` time, `O(n)` space.
- **Python toolkit:** This problem uses only Python built-ins (`list`, tuples `(start, height)`, `range`, `max`)—no standard-library imports are needed.
  - Iterating `for i in range(len(heights) + 1)` with `height = heights[i] if i < len(heights) else 0` appends a virtual height-`0` sentinel bar without mutating the caller's `heights` list.
  - Unpacking `left, prev_height = stack.pop()` keeps area math readable (`prev_height * (i - left)`).

---

## 2. Problem Reframing
- **In plain English:** Given an array of non-negative bar heights (each of width `1`), find the maximum area of an axis-aligned rectangle fitting inside the histogram—equivalently, maximize `(r - l + 1) * min(heights[l..r])` over all contiguous subarrays `[l..r]`.
- **Input → Output:** An integer list `heights` (`1 <= len(heights) <= 10^5`, `0 <= heights[i] <= 10^4`) → a single integer, the maximum rectangular area (which can be `0` if all bars have height `0`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| Rectangle height over `[l..r]` is limited by the *minimum* bar in `[l..r]` | Any optimal rectangle has height equal to some bar `heights[k]` and expands left/right until hitting the **next smaller element** on each side. |
| Need nearest smaller bar to the left and right for every index | Classic signature of a **monotonic increasing stack**. |
| `1 <= heights.length <= 10^5` | `O(n^2)` subarray enumeration (`~5 * 10^9` pairs) will TLE; need `O(n)` amortized time. |
| `0 <= heights[i] <= 10^4` | Height `0` is legal input and acts as a natural flush sentinel at index `n` (forces all positive bars to pop). |

**What this rules out:**
- **Two pointers from both ends (like Container With Most Water):** In a container, only the two endpoint bars determine the height; in a histogram, *every* bar between `l` and `r` constrains the height, so shrinking the shorter endpoint can skip the optimal interior peak.
- **Sliding window:** The rectangle width and height trade off non-monotonically; expanding the window can either increase or decrease area.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (Two pointers shrinking the shorter side):** Start with `l = 0, r = n - 1`, compute `(r - l + 1) * min(heights[l..r])`, and move the shorter endpoint inward (as in Container With Most Water).
  - **Counterexample:** `heights = [5, 5, 5, 1, 6]` (true answer is `15` from `[5, 5, 5]`)
    - `l = 0 (5), r = 4 (6)` → `min = 1`, area `5`; since `5 < 6`, advance `l` to `1`.
    - `l = 1 (5), r = 4 (6)` → `min = 1`, area `4`; since `5 < 6`, advance `l` to `2`.
    - `l = 2 (5), r = 4 (6)` → `min = 1`, area `3`; since `5 < 6`, advance `l` to `3`.
    - `l = 3 (1), r = 4 (6)` → `min = 1`, area `2`; advance `l` to `4` → area `6`.
    - Because `heights[4] = 6` pins `r` in place, the pointer skips right over all three `5`-tall bars and returns `6` instead of `15`! (Additionally, recomputing `min(heights[l..r])` on each shrink is not `O(1)`.)
- **Second instinct (Brute force all `[i..j]` pairs with running min):** Fix left endpoint `i`, sweep `j` right while maintaining `min_height`.
  - **Bottleneck:** With `n = 10^5`, this checks `n * (n + 1) / 2 ≈ 5 * 10^9` pairs → `O(n^2)` TLE.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Every maximal rectangle is anchored by at least one bar whose full height equals the rectangle's height. As we sweep left to right, as long as bars keep rising, active rectangles can keep stretching rightward. The moment a shorter bar arrives at index `i`, every taller bar waiting on the stack **cannot extend past `i - 1`**—so its exact maximal width is known right then and there! Meanwhile, the shorter incoming bar can stretch *backward* across every taller bar it just popped.
- **State / Invariant:**
  - `stack` stores `(start, height)` pairs with **strictly increasing** `height`s from bottom to top.
  - Every entry `(start, height)` on the stack is *still active*: all bars in `heights[start .. i-1]` have height `>= height`, and `start` is the earliest possible left edge for a rectangle of height `height`.
- **Transition / Progression:**
  - At index `i` with `height` (using `0` at `i == n` to flush):
    - Set `start = i`.
    - While the stack top has `prev_height > height`: pop `(left, prev_height)`, score `prev_height * (i - left)`, and update `start = left` (the current bar inherits the popped bar's left reach).
    - Push `(start, height)` only if the stack is empty or `stack[-1][1] < height`. If `stack[-1][1] == height`, do *not* push—the existing entry on top already has the same height with a strictly earlier `start`, which always yields a wider rectangle.

---

## 6. Visual Dry Run
Tracing **Example 1** (`heights = [2, 1, 5, 6, 2, 3]`) with virtual trailing sentinel `0` at `i = 6`:

```text
i | h | Popped (left, prev_h) → area = prev_h * (i - left) | start | Stack [(start, h)]           | best
--+---+----------------------------------------------------+-------+------------------------------+-----
0 | 2 | (none)                                             |   0   | [(0,2)]                      |  0
1 | 1 | (0,2) → 2*(1-0) = 2                                |   0   | [(0,1)]                      |  2
2 | 5 | (none)                                             |   2   | [(0,1), (2,5)]               |  2
3 | 6 | (none)                                             |   3   | [(0,1), (2,5), (3,6)]        |  2
4 | 2 | (3,6) → 6*(4-3) = 6;  (2,5) → 5*(4-2) = 10 ★       |   2   | [(0,1), (2,2)]               | 10
5 | 3 | (none)                                             |   5   | [(0,1), (2,2), (5,3)]        | 10
6 | 0 | (5,3) → 3*(6-5) = 3;  (2,2) → 2*(6-2) = 8;         |   0   | [(0,0)]                      | 10
  |   | (0,1) → 1*(6-0) = 6                                |       |                              |

Final answer: 10 (height 5 from index 2 to 3, width 4 - 2 = 2)
```

Key decision at `i = 4` (`h = 2`): popping `(3, 6)` and `(2, 5)` scores the winning area `10` AND rewinds `start` from `4` back to `2`, so later at `i = 6` the bar of height `2` correctly scores `2 * (6 - 2) = 8` across indices `2..5`.

---

## 7. Implementation Blueprint
1. **Initialize:** Create an empty `stack` (for `(start, height)` pairs) and set `best = 0`.
2. **Main loop:** Iterate `i` from `0` through `len(heights)` inclusive. Let `height = heights[i]` when `i < len(heights)`, else `0` (trailing flush sentinel). Set `start = i`.
3. **Update / Transition:**
   - While `stack` is non-empty and `stack[-1][1] > height`:
     - Pop `(left, prev_height)`.
     - Update `best = max(best, prev_height * (i - left))`.
     - Update `start = left`.
   - If `stack` is empty or `stack[-1][1] < height`, push `(start, height)` onto `stack`.
4. **Finalize:** Return `best`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single bar (e.g., `[7]` or `[0]`): pushed at `i = 0`, flushed by sentinel at `i = 1`, scoring `7 * 1 = 7` or `0`.
  - Strictly increasing bars (e.g., `[1, 2, 3, 4]`): nothing pops during `0..n-1`; without the trailing height-`0` sentinel (or an explicit post-loop flush), `best` would wrongly stay `0`!
  - All equal bars (e.g., `[5, 5, 5]`): only `(0, 5)` stays on the stack; sentinel flushes it at `i = 3` for `5 * (3 - 0) = 15`.
  - Zero-height bars inside the array (e.g., `[4, 0, 4]`): the `0` at index 1 pops `(0, 4)` so the two `4`-tall bars never merge across the gap.
- **Implementation traps:**
  - **Forgetting `start = left` during pops:** Pushing `(i, height)` instead of `(start, height)` loses the backward extension across taller popped bars—for `[2, 1, 5, 6, 2, 3]`, bar `1` at index `1` would compute `1 * 5 = 5` instead of `1 * 6 = 6`, and on `[5, 4, 3]` it would miss the `3 * 3 = 9` rectangle!
  - **Mutating the input list (`heights.append(0)`):** Works if you pop it afterward, but using `i < len(heights)` avoids unexpected side effects on the caller's input.
  - **Confusing strict `<` vs `<=` on push:** Pushing duplicate heights isn't wrong for correctness, but keeping heights strictly increasing (`stack[-1][1] < height`) preserves the earliest `start` and avoids redundant stack entries.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `85. Maximal Rectangle` | Not in repo | Direct 2D extension: treats each binary matrix row as the base of a histogram and runs this exact algorithm per row. |
| `42. Trapping Rain Water` | `run 42` | Dual monotonic-stack problem: uses a *decreasing* stack (or two pointers) to sum trapped water valleys between taller walls instead of finding the largest rectangle. |
| `739. Daily Temperatures` | `run 739` | Simpler monotonic-stack warm-up that finds only the next greater element to the right rather than both left and right smaller boundaries. |
| `11. Container With Most Water` | `run 11` | Visually similar bar-and-area problem, but interior bars don't block the container, making `O(n)` two pointers work where they fail here. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why must we rewind `start = left` every time we pop a taller bar from the stack—what rectangle gets missed if we push `(i, height)` instead?
2. What breaks on strictly increasing inputs like `[1, 2, 3, 4]` if you omit the virtual trailing height-`0` sentinel?
3. Why is the total runtime `O(n)` despite having a `while` loop nested inside the `for` loop?

</details>
