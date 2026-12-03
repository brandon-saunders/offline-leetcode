# Preface: 15. 3Sum

> **Topic:** `two-pointers` · **Difficulty:** Medium · **Core Pattern:** Sort + Fixed Pivot + Opposite-Ends Two Pointers

---

## 1. Prerequisites & Core Concepts

### Sorting + Opposite-Ends Two Pointers
- **What it is:** Sorting transforms an unordered array into a monotonic sequence where (1) sum adjustments become directional and (2) identical values sit next to each other. Fixing one element reduces a 3-element sum problem to a sorted 2-element sum problem on the suffix.
- **How it works:** On a sorted subarray `values[left..right]`, increasing `left` can only increase (or keep equal) the pair sum, while decreasing `right` can only decrease (or keep equal) it. That lets a single $O(n)$ linear sweep find *all* pairs summing to `-values[first]` without a hash table.
- **Key operations & costs:**
  - `sorted(nums)` — $O(n \log n)$ time, $O(n)$ auxiliary space (Timsort + copy)
  - Outer pivot loop over `first` — $O(n)$ iterations
  - Inner two-pointer sweep per pivot — $O(n)$ time, $O(1)$ extra space
  - Duplicate skipping via adjacent equality checks — $O(1)$ amortized per element
  - Overall: $O(n^2)$ time, $O(n)$ auxiliary space (excluding output list)
- **Python toolkit:** No standard-library imports are needed—this problem uses only Python built-ins:
  - `sorted(nums)` returns a new sorted `list` in $O(n \log n)$ without mutating the caller's input.
  - `range(n - 2)` cleanly bounds the outer pivot so at least two elements remain for `left` and `right`.
  - List literals `[values[first], values[left], values[right]]` appended to `result` preserve sorted triplet order naturally.

---

## 2. Problem Reframing
- **In plain English:** Find every unique combination of three values from `nums` (coming from three distinct indices) that add up to `0`. Duplicates in `nums` may be reused *within* a triplet if they occupy different indices (e.g., `[-1, -1, 2]`), but the same value triplet must never appear twice in the answer.
- **Input → Output:** `nums: list[int]` of length $n \ge 3$ → `list[list[int]]` containing all distinct zero-sum value triplets in any order; return `[]` if none exist.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Return every distinct value triplet ... whose sum is zero" | Classic $k$-Sum ($k = 3$); fix $k - 2 = 1$ element and solve sorted Two Sum on the remaining suffix |
| "Do not repeat a triplet even if several index choices produce it" | Sorting groups equal values adjacently so duplicates can be skipped in $O(1)$ without hashing tuples |
| `3 <= len(nums) <= 3000` | $O(n^3)$ ($\approx 4.5 \times 10^9$ triplets) TLEs, while $O(n^2)$ ($\approx 4.5 \times 10^6$ ops) comfortably passes |
| "Both the triplets and their elements may appear in any order" | Original indices are NOT required in the output, so sorting the array is completely free |

**What this rules out:**
- **Sliding window:** The array contains negative numbers (`-10^5 <= nums[i] <= 10^5`) and requires 3 non-contiguous elements, not a contiguous subarray.
- **Returning original indices:** Unlike *Two Sum*, we return values, not indices—so we don't need to track `(value, index)` pairs when sorting.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Run three nested loops `(i, j, k)` to test every triplet, sort each matching triplet into a `tuple`, and deduplicate with a `set`.
- **Counterexample / Bottleneck:**
  - **Time blowup:** With `n = 3000`, there are $\binom{3000}{3} \approx 4.5 \times 10^9$ index triplets—far beyond a 1-second time limit.
  - **Even an unsorted hash-set 2Sum trap:** Putting all elements in a hash map first and looking up `-(nums[i] + nums[j])` still runs into messy index-collision bugs (e.g., on `nums = [-2, 1]`, seeing `1` at the same index twice) and requires sorting/hashing every valid triplet into a deduplication set. Sorting upfront solves both speed and deduplication cleanly.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** After sorting `nums` into `values`, any valid triplet has a canonical non-decreasing form `values[first] <= values[left] <= values[right]`. Fixing `first` reduces the problem to finding all unique pairs `(values[left], values[right])` in `values[first + 1:]` summing to `-values[first]`.
- **State / Invariant:**
  - Every triplet starting with a value smaller than `values[first]` has already been found and recorded.
  - Within a fixed `first`, every pair involving an index strictly outside `[left, right]` (within `first + 1 .. n - 1`) has either been recorded or proven unable to sum to `0` with any remaining element in `[left, right]`.
- **Transition / Progression:**
  - **Early stop:** If `values[first] > 0`, since the array is sorted, `values[left] >= values[first] > 0` and `values[right] > 0`, so the sum can never be `0`—`break` immediately.
  - **Outer dedup:** If `first > 0` and `values[first] == values[first - 1]`, every triplet starting with this value was already explored at `first - 1`—`continue`.
  - **Inner sweep:** Compute `total = values[first] + values[left] + values[right]`.
    - `total < 0` → `left += 1` (need a larger sum).
    - `total > 0` → `right -= 1` (need a smaller sum).
    - `total == 0` → record the triplet, move *both* `left += 1` and `right -= 1`, then advance past any duplicate values on both sides so the same pair isn't recorded again.

---

## 6. Visual Dry Run
Example 1: `nums = [-1, 0, 1, 2, -1, -4]` → sorted `values = [-4, -1, -1, 0, 1, 2]`

```text
Index:   0   1   2  3  4  5
values: [-4, -1, -1, 0, 1, 2]

first = 0 (val = -4):
  left=1 (-1), right=5 (2) -> total = -3 < 0 -> left=2
  left=2 (-1), right=5 (2) -> total = -3 < 0 -> left=3
  left=3 ( 0), right=5 (2) -> total = -2 < 0 -> left=4
  left=4 ( 1), right=5 (2) -> total = -1 < 0 -> left=5 (stop)

first = 1 (val = -1):
  left=2 (-1), right=5 (2) -> total =  0 == 0 -> RECORD [-1, -1, 2]; left=3, right=4
  left=3 ( 0), right=4 (1) -> total =  0 == 0 -> RECORD [-1,  0, 1]; left=4, right=3 (stop)

first = 2 (val = -1):
  values[2] == values[1] (-1 == -1) -> SKIP duplicate pivot!  <-- avoids duplicate [-1, 0, 1]

first = 3 (val = 0):
  left=4 ( 1), right=5 (2) -> total =  3 > 0 -> right=4 (stop)

Final result: [[-1, -1, 2], [-1, 0, 1]]
```

Notice why we skip when `values[first] == values[first - 1]` (looking backward, not forward): at `first = 1`, we *must* keep the first `-1` so it can pair with the second `-1` at `left = 2` to form `[-1, -1, 2]`.

---

## 7. Implementation Blueprint
1. **Initialize:** Sort a copy `values = sorted(nums)`, set `n = len(values)`, and initialize an empty `result` list.
2. **Outer loop (`first` from `0` to `n - 3`):**
   - If `values[first] > 0`, `break` (no remaining triplet can sum to `0`).
   - If `first > 0` and `values[first] == values[first - 1]`, `continue` to skip duplicate pivots.
3. **Inner two-pointer sweep (`left = first + 1`, `right = n - 1`, while `left < right`):**
   - Compute `total = values[first] + values[left] + values[right]`.
   - If `total < 0`, increment `left`.
   - Else if `total > 0`, decrement `right`.
   - Else (`total == 0`):
     - Append `[values[first], values[left], values[right]]` to `result`.
     - Move both pointers inward (`left += 1`, `right -= 1`).
     - While `left < right` and `values[left] == values[left - 1]`, increment `left`.
     - While `left < right` and `values[right] == values[right + 1]`, decrement `right`.
4. **Finalize:** Return `result`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - All zeros (`[0, 0, 0]` or `[0, 0, 0, 0]`): must return `[[0, 0, 0]]` exactly once—note the early stop must be strictly `values[first] > 0`, NOT `>= 0`!
  - No valid triplet (e.g., `[0, 1, 1]` or all positives / all negatives): returns `[]`.
  - Minimum length (`n = 3`): outer loop runs once (`first = 0`), checking the single triplet.
- **Implementation traps:**
  - **Looking forward instead of backward for duplicate pivots:** Checking `values[first] == values[first + 1]` skips `first = 1` on `[-4, -1, -1, 0, 1, 2]` and drops `[-1, -1, 2]`. Always compare against `first - 1`.
  - **Forgetting `left < right` in inner dedup `while` loops:** Without the bounds guard, inputs like `[0, 0, 0]` cause `left` to walk past `right` or out of bounds (`IndexError`).
  - **Stopping the inner loop on the first match:** A single `first` value can participate in multiple valid triplets (e.g., `first = -1` produces both `[-1, -1, 2]` and `[-1, 0, 1]`). Never `break` after finding one zero-sum pair.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `167. Two Sum II - Input Array Is Sorted` | `run 167` | The exact inner two-pointer subroutine used inside 3Sum's outer loop. |
| `16. 3Sum Closest` | Not in repo | Same Sort + Two Pointers skeleton, but minimizes `abs(total - target)` instead of collecting all exact zero-sum matches (no deduplication needed). |
| `18. 4Sum` | Not in repo | Extends this pattern by one extra outer loop and duplicate-skip layer to reach $O(n^3)$ for arbitrary `target`. |
| `259. 3Sum Smaller` | Not in repo | Same Sort + Two Pointers setup, but counts pairs in bulk (`right - left`) whenever `total < target` instead of enumerating unique triplets. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why must the duplicate-pivot check compare `values[first]` with `values[first - 1]` rather than `values[first + 1]`?
2. Why is `if values[first] > 0: break` valid here, and what goes wrong if you change `>` to `>=`?
3. After recording a valid triplet, why do we advance *both* `left` and `right` and then skip adjacent duplicates on both sides?

</details>
