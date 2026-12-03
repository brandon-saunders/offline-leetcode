# Preface: 973. K Closest Points to Origin

> **Topic:** `heap-and-priority-queue` · **Difficulty:** Medium · **Core Pattern:** Fixed-Size Max-Heap (Top-K Smallest via Squared Distance)

---

## 1. Prerequisites & Core Concepts
### Fixed-Size Max-Heap (Negated Min-Heap)
- **What it is:** A binary max-heap capped at `k` entries that holds the `k` closest candidate points seen so far, keeping the *farthest* of those `k` candidates at the root for instant eviction.
- **How it works:** To keep the `k` **smallest** distances, you want to kick out whichever candidate is **largest** whenever the collection grows to `k + 1`. Because Python's `heapq` is a min-heap, negating the squared distance (`-(x * x + y * y)`) flips the ordering so the largest distance becomes the most negative key and sits right at `heap[0]`.
- **Key operations & costs:**
  - `heappush(heap, (-dist_sq, idx))`: `O(log k)` time.
  - `heappop(heap)`: Evict the farthest point when `len(heap) > k` in `O(log k)` time.
  - Total over `n` points: `O(n log k)` time and `O(k)` auxiliary space.
- **Python toolkit:**
```python
from heapq import heappop, heappush
```
  - Store `(-dist_sq, idx)` rather than `(-dist_sq, point)` (or `(-dist_sq, x, y)`): storing the unique integer `idx` breaks distance ties cleanly and avoids comparing list objects.
  - Comparing `x * x + y * y` directly gives the exact same order as `sqrt(x * x + y * y)` because `sqrt` is strictly increasing on non-negative numbers—staying in exact integer arithmetic eliminates floating-point precision bugs and unnecessary work.

---

## 2. Problem Reframing
- **In plain English:** Given a list of 2D coordinates `(x, y)` and an integer `k`, pick the `k` points with the smallest straight-line distance from `(0, 0)`. Return those `k` points in any order.
- **Input → Output:** Given `points: list[list[int]]` (`1 <= k <= len(points) <= 10^4`) and `k: int`, return a list of `k` points `[x, y]` whose Euclidean distances to `(0, 0)` are the `k` smallest. The chosen set is guaranteed to be unique (ignoring output order).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Return the `k` points nearest to the origin … in any order" | Classic top-`k` *smallest* selection problem—full sorting does extra work ordering all `n` points and ordering the final `k`. |
| "Under Euclidean distance" | `sqrt(x^2 + y^2)` is monotonic with `x^2 + y^2`, so drop the square root and compare exact integers `x * x + y * y`. |
| `1 <= k <= len(points) <= 10^4`, `-10^4 <= x_i, y_i <= 10^4` | `O(n log k)` with `O(k)` space beats full `O(n log n)` sort (especially when `k << n`), and `x^2 + y^2 <= 2 × 10^8` never overflows (Python ints are arbitrary-precision anyway). |
| Output order does not matter | A fixed-size max-heap (or `O(n)` average Quickselect) can return its `k` elements directly without sorting them at the end. |

**What this rules out:**
- **Min-Heap of All `n` Points:** Pushing all `n` points into a min-heap and popping `k` times uses `O(n)` extra space instead of `O(k)` (and `O(n + k log n)` time, which degrades when `k` is large or data arrives as a stream).
- **2D Spatial Trees (k-d Tree / Quadtree):** Overkill for a single batch query against a single fixed reference point `(0, 0)`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (1 — Full sort + slice):** `sorted(points, key=...)[:k]`.
  - **Bottleneck:** Sorts all `n` points (`O(n log n)` time and `O(n)` auxiliary space) even when `k = 5` and `n = 10^6`, doing wasted ordering work both on the `n - k` discarded points and among the `k` returned points.
- **First instinct (2 — Using a min-heap of size `k`):** Because the problem asks for the `k` *closest* (smallest distances), it is easy to reach for a min-heap and pop when `len(heap) > k`.
  - **Counterexample:** `points = [[3, 3], [5, -1], [-2, 4]]` (`dist_sq = 18, 26, 20`) with `k = 2`.
    - A size-`2` **min**-heap pushes `18`, pushes `26`, pushes `20`, and then pops the *minimum* `18` (`[3, 3]`), wrongly keeping the two *farthest* points `[5, -1]` and `[-2, 4]`!
    - A size-`2` **max**-heap evicts the *maximum* `26` (`[5, -1]`), rightly keeping `[3, 3]` and `[-2, 4]`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Keeping the `k` *smallest* items is equivalent to repeatedly discarding the *largest* item whenever you hold `k + 1` candidates. Negating `x * x + y * y` turns Python's min-heap into a max-heap where the single worst (farthest) candidate sits at `heap[0]`.
- **State / Invariant:**
  - After processing the first `i` points, `heap` contains `min(i, k)` tuples `(-dist_sq, idx)` representing the `min(i, k)` closest points seen so far.
  - `heap[0]` is always the **farthest** point currently in the top-`k` candidate set (`-heap[0][0]` is the current cutoff distance).
- **Transition / Progression:**
  - For each point `(x, y)` at index `idx`, compute `dist_sq = x * x + y * y` and push `(-dist_sq, idx)` onto `heap`.
  - If `len(heap) > k`, pop `heap[0]` to evict the farthest candidate.
  - After scanning all `n` points, every remaining entry in `heap` is guaranteed to belong to the `k` closest points, so simply map their indices back to `points[idx]`.

---

## 6. Visual Dry Run
**Example 2:** `points = [[3, 3], [5, -1], [-2, 4]]`, `k = 2`

```text
Step | Point    | dist_sq | Push Tuple | Heap Before Pop                 | Size > 2? | Popped    | Heap After
-----+----------+---------+------------+---------------------------------+-----------+-----------+---------------------------
  1  | [3, 3]   |   18    | (-18, 0)   | [(-18, 0)]                      | No        | —         | [(-18, 0)]
  2  | [5, -1]  |   26    | (-26, 1)   | [(-26, 1), (-18, 0)]            | No        | —         | [(-26, 1), (-18, 0)]
  3  | [-2, 4]  |   20    | (-20, 2)   | [(-26, 1), (-18, 0), (-20, 2)]  | Yes       | (-26, 1)  | [(-20, 2), (-18, 0)]

Extract [points[idx] for _, idx in heap]:
  idx = 2 -> [-2, 4]
  idx = 0 -> [3, 3]
Return [[-2, 4], [3, 3]]   (any order is valid)
```

*Key decision at Step 3:* `[-2, 4]` has squared distance `20 < 26`. Pushing `(-20, 2)` leaves `(-26, 1)` at the min-heap root (most negative = farthest point), so `heappop` evicts `[5, -1]` in `O(log k)`.

---

## 7. Implementation Blueprint
1. **Initialize:** Create an empty list `heap = []`.
2. **Main loop:** Iterate over `idx, (x, y)` in `enumerate(points)`.
3. **Update & evict:**
   - Compute `dist_sq = x * x + y * y`.
   - Push `(-dist_sq, idx)` onto `heap`.
   - If `len(heap) > k`, call `heappop(heap)` to discard the farthest candidate.
4. **Finalize:** Return `[points[idx] for _, idx in heap]`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `k == len(points)`: Every point is kept (`len(heap) > k` is never triggered), returning all points.
  - `k == 1` (Example 1): Heap holds at most 1 element after each eviction (`O(1)` pop/push), returning the single closest point.
  - Origin point `[0, 0]` or negative coordinates (`[-2, 4]`): Squaring handles zeros and negatives cleanly (`(-2)^2 = 4`, `0^2 = 0`).
  - Tied distances among non-boundary points (e.g., `[1, 2]` and `[2, 1]` both have `dist_sq = 5`): Including `idx` in `(-dist_sq, idx)` ensures distinct tie-breakers; the prompt guarantees the `k`-closest *set* is unique.
- **Implementation traps:**
  - **Forgetting the minus sign:** Pushing `(dist_sq, idx)` creates a min-heap and evicts the *closest* points instead of the *farthest*!
  - **Using `math.sqrt`:** Unnecessary and risks floating-point inaccuracy; squared integer distance `x * x + y * y` is exact and strictly monotonic.
  - **Using `(-dist_sq, [x, y])` without care:** While Python *can* compare lists `[x, y]` lexicographically on distance ties, storing `idx` (or `(x, y)`) is lighter and avoids extra list-comparison overhead.
  - **Bonus Quickselect pitfall:** If implementing the `O(n)` average Quickselect bonus, always choose a *random* pivot (`random.randint(left, right)`)—picking a fixed endpoint degrades to `O(n^2)` on sorted inputs.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `703. Kth Largest Element in a Stream` | `run 703` | Exact opposite polarity of the fixed-size heap pattern: uses a size-`k` **min**-heap to keep the `k` *largest* elements rather than a size-`k` **max**-heap for the `k` *smallest*. |
| `215. Kth Largest Element in an Array` | `run 215` | Same choice between a size-`k` heap (`O(n log k)`) and randomized Quickselect (`O(n)` average), returning the `k`-th boundary element itself instead of all `k` winners. |
| `347. Top K Frequent Elements` | `run 347` | Applies the same bounded-size heap eviction pattern after first aggregating item frequencies. |
| `2542. Maximum Subsequence Score` | Not in repo | Uses a fixed-size heap to maintain the top `k` contributors dynamically while sweeping a secondary constraint. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why do we use a **max**-heap (negated distances in Python) instead of a min-heap to find the `k` *closest* points?
2. Why is it mathematically valid to compare `x * x + y * y` instead of `sqrt(x * x + y * y)`?
3. When does a size-`k` max-heap (`O(n log k)`, `O(k)` space) outperform both full sorting (`O(n log n)`) and a full min-heap of all `n` points (`O(n + k log n)`, `O(n)` space)?

</details>
