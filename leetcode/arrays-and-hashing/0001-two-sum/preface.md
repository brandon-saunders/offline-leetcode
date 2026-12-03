# Preface: 1. Two Sum

> **Topic:** `arrays-and-hashing` · **Difficulty:** Easy · **Core Pattern:** Single-Pass Hash Map (Complement Lookup)

---

## 1. Prerequisites & Core Concepts
### Hash Map (Dictionary)
- **What it is:** A key-value lookup table that maps arbitrary hashable keys (here, integer values from `nums`) to associated metadata (here, their array index).
- **How it works:** A hash function converts each key into a bucket index in an internal array, letting you check whether a value has been seen before without scanning all prior elements.
- **Key operations & costs:**
  - Lookup (`key in seen`, `seen[key]`): `O(1)` average, `O(n)` worst-case on hash collisions
  - Insert / update (`seen[key] = val`): `O(1)` average
  - Memory for `k` unique entries: `O(k)`
- **Python toolkit:** This problem uses Python built-ins only — no standard-library imports are needed.
  - `dict` (`seen = {}`): Python's built-in hash table; `needed in seen` checks keys in `O(1)` average time.
  - `enumerate(nums)`: yields `(index, value)` pairs cleanly in a single pass without manual indexing.

---

## 2. Problem Reframing
- **In plain English:** Given an unsorted list of integers and a `target` sum, find the positions of the two distinct entries that add up to `target`. You cannot pair an element with itself, and exactly one valid pair is guaranteed to exist.
- **Input → Output:** Unsorted `nums: list[int]` and integer `target` → a 2-element list `[i, j]` of distinct indices (`i != j`) where `nums[i] + nums[j] == target`, in either order.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "two distinct entries ... whose values sum to `target`" | Every element `x` uniquely determines the exact partner `target - x` it needs — a classic complement-lookup query. |
| `2 <= len(nums) <= 10^4` and follow-up asks to beat `O(n^2)` | `O(n^2)` pair enumeration does up to `~5 × 10^7` checks; trading `O(n)` space for a hash map brings time down to `O(n)`. |
| `-10^9 <= nums[i], target <= 10^9` | Value range is far too large for direct array indexing (`buckets[val]`), so a hash map is required. |
| "Return the indices ... array is unsorted" | Original indices matter, so sorting `nums` directly destroys index positions (and costs `O(n log n)` anyway). |

**What this rules out:**
- **Two pointers on the input array:** Requires sorted order; sorting first costs `O(n log n)` time and still needs `O(n)` space to keep original indices attached.
- **Sliding window:** Elements can be negative (`-10^9`), so subarray sums are not monotonic, and the pair does not need to be contiguous.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either run two nested loops to test every pair `(i, j)` in `O(n^2)` time, or pre-load all elements into a hash map `seen[num] = i` first and then look up `target - num`.
- **Counterexample / Bottleneck:**
  - **Nested loops:** At `n = 10^4`, checking all `n(n - 1) / 2` pairs does ~50 million comparisons and fails the follow-up's sub-quadratic goal.
  - **Insert-before-check (or naive two-pass map without index guard):**
    - On `nums = [3, 2, 4], target = 6`, inserting `seen[3] = 0` *before* checking `needed = 6 - 3 = 3` finds `3` at index `0` and illegally returns `[0, 0]` (reusing the same entry).
    - On `nums = [3, 3], target = 6`, pre-populating `seen = {num: i for i, num in enumerate(nums)}` overwrites index `0` with `1`, losing the first `3`'s position if you don't handle duplicates carefully.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Instead of searching forward for a partner for `nums[i]`, look *backward* in `O(1)` time: as you scan left to right, ask "have I already seen `target - nums[i]`?" Every valid pair `(i, j)` with `i < j` is guaranteed to be discovered at the moment you reach the *second* index `j`.
- **State / Invariant:** At the start of iteration `i`, the dictionary `seen` maps every value in `nums[0..i-1]` to an index strictly less than `i`, and no two elements in `nums[0..i-1]` sum to `target`.
- **Transition / Progression:**
  1. Compute `needed = target - nums[i]`.
  2. Query `needed in seen` *before* mutating `seen`. Because `seen` contains only indices `< i`, any match automatically satisfies `seen[needed] != i` — impossible to self-match, yet duplicate values like `[3, 3]` pair cleanly when `i = 1` finds `seen[3] = 0`.
  3. Record `seen[nums[i]] = i` and advance `i`.

---

## 6. Visual Dry Run
Tracing **Example 2**: `nums = [3, 2, 4]`, `target = 6` (chosen because `i = 0` tests the self-match guard).

```text
Initial: seen = {}

Step | i | num | needed = 6 - num | needed in seen? | Action / Decision
-----+---+-----+------------------+-----------------+------------------------------------
  1  | 0 |  3  |        3         | No  (seen={})   | Key check BEFORE insert avoids [0,0]
     |   |     |                  |                 | Insert seen[3] = 0 -> {3: 0}
  2  | 1 |  2  |        4         | No              | Insert seen[2] = 1 -> {3: 0, 2: 1}
  3  | 2 |  4  |        2         | Yes (idx = 1)   | Match found! Return [1, 2]
```

And on **Example 3** (`nums = [3, 3]`, `target = 6`):
- `i = 0, num = 3`: `needed = 3` is not in `{}` → insert `seen[3] = 0`.
- `i = 1, num = 3`: `needed = 3` IS in `{3: 0}` → return `[0, 1]` before overwriting `seen[3]`.

---

## 7. Implementation Blueprint
1. **Initialize:** Create an empty dictionary `seen` to store `value -> index` for previously visited elements.
2. **Main loop:** Iterate through `nums` with both index `i` and value `num`.
3. **Update / Transition:**
   - Compute `needed = target - num`.
   - If `needed` is already a key in `seen`, immediately return `[seen[needed], i]`.
   - Otherwise, store `seen[num] = i`.
4. **Finalize:** Since exactly one solution is guaranteed, the loop always returns early; return an empty list as a defensive fallback.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Minimum length `n = 2` with identical values (`[3, 3], target = 6`): must pair index `0` with index `1`.
  - Negative numbers and zero (`[-3, 4, 3, 90], target = 0`): never assume `nums[i] <= target` or prune values larger than `target`.
  - Large values (`±10^9`): Python `int` has arbitrary precision, so `target - num` never overflows (unlike 32-bit `int` in C++/Java).
- **Implementation traps:**
  - **Inserting before checking:** Putting `seen[num] = i` above the `if needed in seen:` check causes self-matching whenever `2 * num == target`.
  - **Overwriting duplicate values:** What if a non-answer duplicate appears twice (e.g. `[1, 1, 5], target = 6`)? Overwriting `seen[1]` from `0` to `1` is harmless here only because the problem guarantees a *unique* valid answer (so `[1, 1, 5], target = 6` cannot occur); if the duplicate *is* the answer (`[3, 3], target = 6`), the check triggers before any overwrite happens.
  - **Returning values instead of indices:** Double-check you return `[seen[needed], i]`, not `[needed, num]`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `167. Two Sum II - Input Array Is Sorted` | `run 167` | Same complement-sum goal, but sorted input lets you drop the `O(n)` hash map for `O(1)`-space two pointers. |
| `15. 3Sum` | `run 15` | Generalizes pair sum to triplets; switches to sorting + two pointers to handle duplicate triplets cleanly. |
| `454. 4Sum II` | Not in repo | Scales the complement hash-map pattern to four arrays by splitting them into two `O(n^2)` pair-sum frequency maps. |
| `217. Contains Duplicate` | `run 217` | Shares the exact single-pass `seen` lookup structure, using a hash set when indices aren't needed. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why must you check `target - num in seen` *before* writing `seen[num] = i`? Give an input that breaks if you swap those two lines.
2. How does the single-pass hash map handle duplicate values like `nums = [3, 3], target = 6` without losing the first index?
3. Why isn't sorting + two pointers strictly better than the hash map here?

</details>
