# Preface: 11. Container With Most Water

> **Topic:** `two-pointers` · **Difficulty:** Medium · **Core Pattern:** Opposite-Ends Two Pointers (Greedy Pruning)

---

## 1. Prerequisites & Core Concepts

### Opposite-Ends Two Pointers
- **What it is:** A technique that places one index pointer at the start of a sequence (`left = 0`) and another at the end (`right = n - 1`), then shrinks the search window inward one step at a time until the pointers meet.
- **How it works:** Instead of enumerating all $\binom{n}{2}$ endpoint pairs, each pointer move uses a structural guarantee (monotonicity or a bottleneck bound) to safely discard an entire family of suboptimal pairs in $O(1)$ time.
- **Key operations & costs:**
  - Read endpoint values `height[left]`, `height[right]` — $O(1)$
  - Compute container area `(right - left) * min(height[left], height[right])` — $O(1)$
  - Advance one pointer inward (`left += 1` or `right -= 1`) — $O(1)$ per step, $n - 1$ steps total
  - Total time $O(n)$, auxiliary space $O(1)$
- **Python toolkit:** No standard-library imports are needed—this problem uses only Python built-ins:
  - `len(height)` to initialize `right = len(height) - 1`.
  - `min(a, b)` and `max(a, b)` (or an explicit `if area > best:` comparison) for concise bottleneck and running-maximum updates.
  - Multiple assignment (`left, right = 0, len(height) - 1`) to keep pointer initialization clean.

---

## 2. Problem Reframing
- **In plain English:** Given an array of nonnegative vertical line heights placed at consecutive integer x-coordinates, pick two distinct lines to form the left and right walls of a rectangle whose height is capped by the shorter of the two walls and whose width is the index distance between them. Maximize that rectangle's area.
- **Input → Output:** `height: list[int]` of length $n \ge 2$ → an integer representing the maximum achievable water area `(j - i) * min(height[i], height[j])` over all $0 \le i < j < n$. (Because `n >= 2` and heights are nonnegative, the answer is always $\ge 0$; if all heights are `0`, the answer is `0`.)

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Choose two lines" and maximize an area determined solely by two endpoints (`i`, `j`) | Pair-optimization problem; shrinking from widest pair inward is a prime candidate for opposite-ends two pointers |
| `2 <= n <= 10^5` | $O(n^2)$ pair enumeration ($\approx 5 \times 10^9$ pairs) will TLE; you need $O(n)$ or $O(n \log n)$ |
| Area = `(right - left) * min(height[left], height[right])` | Width strictly decreases when moving inward, so improvement is *only* possible by replacing the shorter (bottleneck) wall |
| Lines in between do not block or displace water | Unlike elevation-profile water trapping, interior bars are irrelevant—only the two chosen endpoints matter |

**What this rules out:**
- **Sorting the heights:** Destroys the original x-coordinate positions needed for width `right - left`.
- **Monotonic stack / prefix-suffix arrays:** Useful when every interior bar contributes or constrains the answer (as in *Trapping Rain Water* or *Largest Rectangle in Histogram*), whereas here only two endpoints define the container.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either (a) brute-force every pair `(left, right)`, or (b) greedily pick the two tallest lines (or move whichever pointer has the taller inward neighbor).
- **Counterexample / Bottleneck:**
  - **Brute force:** Checks $n(n - 1)/2$ pairs. At $n = 10^5$, that is $\approx 5 \times 10^9$ iterations—far too slow.
  - **Two tallest lines fail:** Take `height = [10, 10, 1, 1, 1, 1, 1, 1, 1, 1, 5]`. The two tallest lines are at indices `0` and `1`, yielding area `(1 - 0) * min(10, 10) = 10`. Pairing index `0` (`10`) with index `10` (`5`) yields `(10 - 0) * min(10, 5) = 50`.
  - **Moving the taller pointer fails:** Starting at `(0, 8)` on `[1, 8, 6, 2, 5, 4, 8, 3, 7]`, if you move `right` (height `7`) instead of `left` (height `1`), every subsequent pair using `left = 0` is still capped at height `1` with strictly smaller width, so you can never beat area `8`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Start at maximum width `(0, n - 1)`. Suppose `height[left] <= height[right]`. What happens if we keep `left` fixed and pair it with *any* other line `k` strictly inside (`left < k < right`)?
  - The new width `k - left` is strictly smaller than `right - left`.
  - The new usable height `min(height[left], height[k])` is at most `height[left]`.
  - Therefore, `(k - left) * min(height[left], height[k]) < (right - left) * height[left]`.
  Every remaining container using the shorter line `left` is mathematically guaranteed to be smaller than the container we just measured! So discarding `left` loses zero optimal candidates.
- **State / Invariant:** At the start of every iteration, `best` holds the maximum area among all pairs that include at least one discarded index (`< left` or `> right`). Thus, any strictly better pair *must* have both endpoints inside `[left, right]`.
- **Transition / Progression:** Compute the area for `(left, right)`, update `best`, and advance whichever pointer sits on the shorter line (`left += 1` if `height[left] <= height[right]`, else `right -= 1`). When both heights are equal, moving either pointer is valid because *neither* wall can form a larger container with any interior line of narrower width (in fact, even moving both is safe, though moving one keeps the code minimal).

---

## 6. Visual Dry Run
Example 1: `height = [1, 8, 6, 2, 5, 4, 8, 3, 7]` (indices `0` to `8`)

```text
Step | left (h) | right (h) | width | min_h | area | best | Action (discard shorter)
-----+----------+-----------+-------+-------+------+------+-------------------------
  1  |  0 (1)   |   8 (7)   |   8   |   1   |   8  |   8  | 1 <= 7 -> left = 1
  2  |  1 (8)   |   8 (7)   |   7   |   7   |  49  |  49  | 8 >  7 -> right = 7   <-- optimal!
  3  |  1 (8)   |   7 (3)   |   6   |   3   |  18  |  49  | 8 >  3 -> right = 6
  4  |  1 (8)   |   6 (8)   |   5   |   8   |  40  |  49  | 8 <= 8 -> left = 2    <-- tie: either side ok
  5  |  2 (6)   |   6 (8)   |   4   |   6   |  24  |  49  | 6 <= 8 -> left = 3
  6  |  3 (2)   |   6 (8)   |   3   |   2   |   6  |  49  | 2 <= 8 -> left = 4
  7  |  4 (5)   |   6 (8)   |   2   |   5   |  10  |  49  | 5 <= 8 -> left = 5
  8  |  5 (4)   |   6 (8)   |   1   |   4   |   4  |  49  | 4 <= 8 -> left = 6 (stop: left == right)
```

Key moment at **Step 2**: `(1, 8)` achieves area `7 * 7 = 49`. Because `height[8] = 7 < height[1] = 8`, no narrower container using index `8` can exceed `49`, so we safely discard `right = 8` while preserving the taller wall at index `1`.

---

## 7. Implementation Blueprint
1. **Initialize:** Set `left = 0`, `right = len(height) - 1`, and `best = 0`.
2. **Main loop:** Continue while `left < right` (two distinct lines are required for a positive-width container).
3. **Update / Transition:**
   - Compute `area = (right - left) * min(height[left], height[right])` and update `best` if `area > best`.
   - Compare endpoint heights: if `height[left] <= height[right]`, increment `left`; otherwise decrement `right`.
4. **Finalize:** Once `left == right`, every pair has been either evaluated or safely eliminated—return `best`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Minimum length (`n = 2`, e.g., `[1, 1]`): loop executes once and returns `1`.
  - Zero heights (e.g., `[0, 0]` or `[0, 5]`): area is `0`; initializing `best = 0` handles this naturally.
  - All equal heights (e.g., `[5, 5, 5, 5]`): widest pair `(0, n - 1)` is optimal; tie-breaking moves pointers inward without harm.
- **Implementation traps:**
  - **Wrong loop condition (`left <= right`):** Harmless for area (width `0`), but unnecessary extra iteration. Keep `left < right`.
  - **Forgetting to handle ties (`<` vs `<=`):** If you use `if height[left] < height[right]: left += 1` and `elif height[left] > height[right]: right -= 1` without a tie branch, equal heights cause an infinite loop! Always use `if ... <= ...` with `else`.
  - **Updating `best` after moving a pointer:** Always compute the current container's area *before* advancing `left` or `right`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `42. Trapping Rain Water` | `run 42` | Also uses opposite-ends two pointers on bar heights, but accumulates water across *every* interior bar bounded by running prefix/suffix walls rather than picking two endpoints. |
| `167. Two Sum II - Input Array Is Sorted` | `run 167` | Uses the same inward-shrinking pointer elimination proof, driven by sorted sum monotonicity instead of width-vs-min-height dominance. |
| `84. Largest Rectangle in Histogram` | `run 84` | Also maximizes a width × height rectangle, but the rectangle must stay *below* every bar in the span, requiring a monotonic stack instead of two pointers. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. When `height[left] < height[right]`, why is it mathematically impossible for any pair `(left, k)` with `left < k < right` to beat `(left, right)`?
2. What happens when `height[left] == height[right]`—why doesn't it matter which pointer moves inward?
3. Why does *Container With Most Water* ignore bars strictly between `left` and `right`, whereas *Trapping Rain Water* must account for every bar?

</details>
