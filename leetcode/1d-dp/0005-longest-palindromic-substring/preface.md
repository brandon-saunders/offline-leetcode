# Preface: 5. Longest Palindromic Substring

> **Topic:** `1d-dp` · **Difficulty:** Medium · **Core Pattern:** Expand Around Center (Two Pointers)

---

## 1. Prerequisites & Core Concepts

### Center Expansion (Palindromic Symmetry)
- **What it is:** A two-pointer technique that grows a palindrome outward from its midpoint rather than checking substrings from their outer endpoints inward.
- **How it works:** Every palindrome is symmetric around a center. An odd-length palindrome (like `"bab"`) is centered on a single character `(i, i)`, while an even-length palindrome (like `"bb"`) is centered on the gap between two adjacent characters `(i, i + 1)`. Starting from each center, decrement `left` and increment `right` while both stay in bounds and `s[left] == s[right]`.
- **Key operations & costs:**
  - Total centers in a string of length `n`: `2n - 1` (or `2n` if including `(n - 1, n)`, which stops immediately).
  - Expansion per center: up to `O(n)` steps (`n / 2` outward comparisons).
  - Total time: `O(n²)` · Auxiliary space: `O(1)`.
- **Python toolkit:** No standard-library imports are needed — Python built-ins handle everything cleanly:
  - `range(len(s))` iterates over every center index `i`.
  - Iterating over the two-tuple `((center, center), (center, center + 1))` unifies odd- and even-length expansions without duplicating loop logic.
  - Tracking integer indices `(best_start, best_length)` avoids creating `O(n)` slices (`s[left:right + 1]`) inside the inner loop; perform a single slice at the end.

### Palindrome Substructure (DP Perspective & Manacher Preview)
- **What it is:** The recursive identity `is_pal(i, j) = (s[i] == s[j]) and is_pal(i + 1, j - 1)`.
- **How it works:** A substring `s[i..j]` is a palindrome if and only if its outer characters match and its interior `s[i+1..j-1]` is already a palindrome (or has length `<= 1`, i.e. `j - i <= 2`). Center expansion evaluates this exact recurrence along each anti-diagonal in `O(1)` space instead of storing an `n × n` boolean DP table.
- **Bonus extension:** Manacher's algorithm reuses previously computed palindrome radii via mirror indices inside a `#`-delimited string to achieve `O(n)` time and `O(n)` space.

---

## 2. Problem Reframing
- **In plain English:** Find the longest contiguous slice of `s` that reads the same forward and backward (case-sensitive). If multiple substrings tie for the longest length, return any one of them.
- **Input → Output:** Given a non-empty alphanumeric string `s` (`len(s) >= 1`), return a longest palindromic substring of `s`. Every single character is a valid palindrome of length `1`, so an answer always exists.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "contiguous substring" that "reads identically from left to right and right to left" | Contiguity fixes every palindrome to one of `2n - 1` centers, enabling outward two-pointer expansion. |
| `1 <= len(s) <= 1000` | `O(n²)` (`~10⁶` operations) runs effortlessly, whereas `O(n³)` (`~10⁹` operations) risks TLE. |
| Case-sensitive matching; digits and English letters only | Direct character equality `s[left] == s[right]` with no normalization or filtering required. |
| Any longest tie is acceptable | Update the best window only on strict improvement (`length > best_length`), avoiding tie-breaking overhead. |

**What this rules out:**
- **Sliding window:** Palindrome validity is not monotonic as you expand or shrink one end — adding a character on the right can turn a non-palindrome (`"ba"`) into a palindrome (`"bab"`), so you cannot safely advance a left pointer.
- **Longest Common Substring with `reversed(s)`:** Reversing `"aacabdkacaa"` produces `"aacakdbacaa"`, whose longest common substring is `"aaca"` — not a palindrome, because the matched slices come from unrelated positions unless you also verify mirrored indices.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (1 — Brute force):** Enumerate all `O(n²)` substrings `s[i:j]` and check `sub == sub[::-1]` in `O(n)` each.
  - **Bottleneck:** Total time is `O(n³)`. At `n = 1000`, there are `~5 × 10⁵` substrings and `~1.7 × 10⁸` character comparisons plus repeated string allocations, which is far slower than expanding from centers.
- **First instinct (2 — Odd centers only):** Expand only from `(i, i)` because you assume every palindrome has a middle character.
  - **Counterexample:** On `s = "cbbd"`, checking only odd centers finds `"c"`, `"b"`, `"b"`, `"d"` (length `1`) and misses `"bb"` (length `2`), whose center is the gap `(1, 2)`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Instead of checking every `(start, end)` pair from the outside in (re-verifying overlapping interiors over and over), anchor at the center and grow outward. Each outward step validates a longer palindrome in `O(1)` time by reusing the smaller palindrome you just confirmed.
- **State / Invariant:**
  - `best_start`, `best_length`: the starting index and length of the longest palindrome discovered across all centers processed so far (initialized to `0` and `1` since `len(s) >= 1`).
  - Inside the `while` loop, whenever `left >= 0`, `right < len(s)`, and `s[left] == s[right]`, the closed slice `s[left..right]` is guaranteed to be a valid palindrome of length `right - left + 1`.
- **Transition / Progression:** For every `center` from `0` to `len(s) - 1`, run the outward expansion twice: once from `(center, center)` for odd lengths and once from `(center, center + 1)` for even lengths. Each failed character match terminates that center immediately because no wider substring sharing that center can be a palindrome.

---

## 6. Visual Dry Run
Tracing `s = "babad"` (indices `0:b, 1:a, 2:b, 3:a, 4:d`):

```text
Init: best_start = 0, best_length = 1 ("b")

center | seed (L, R) | expansions matching s[L] == s[R]          | stop reason        | best (start, len)
-------+-------------+-------------------------------------------+--------------------+------------------
  0    | (0, 0)      | (0,0) "b" (len 1)                         | L = -1 (OOB)       | (0, 1) -> "b"
  0    | (0, 1)      | none ('b' != 'a')                         | mismatch           | (0, 1) -> "b"
  1    | (1, 1)      | (1,1) "a" -> (0,2) "bab" (len 3)  <-- NEW | L = -1 (OOB)       | (0, 3) -> "bab"
  1    | (1, 2)      | none ('a' != 'b')                         | mismatch           | (0, 3) -> "bab"
  2    | (2, 2)      | (2,2) "b" -> (1,3) "aba" (len 3, tie)     | (0,4): 'b' != 'd'  | (0, 3) -> "bab"
  2    | (2, 3)      | none ('b' != 'a')                         | mismatch           | (0, 3) -> "bab"
  3    | (3, 3)      | (3,3) "a" (len 1)                         | (2,4): 'b' != 'd'  | (0, 3) -> "bab"
  3    | (3, 4)      | none ('a' != 'd')                         | mismatch           | (0, 3) -> "bab"
  4    | (4, 4)      | (4,4) "d" (len 1)                         | R = 5 (OOB)        | (0, 3) -> "bab"
  4    | (4, 5)      | none (R = 5 OOB)                          | R = 5 (OOB)        | (0, 3) -> "bab"

Final slice: s[0 : 0 + 3] = "bab"
```

Key decision at `center = 2`: `(1, 3)` produces `"aba"` (length `3`), which ties `best_length = 3`. Because any longest palindrome is accepted, no update is needed and `"bab"` remains the result.

---

## 7. Implementation Blueprint
1. **Initialize:** Set `best_start = 0` and `best_length = 1` (valid because `len(s) >= 1`).
2. **Outer loop over centers:** Iterate `center` from `0` to `len(s) - 1`.
3. **Test both parities:** For each `center`, run the expansion for both seed pairs `(center, center)` (odd) and `(center, center + 1)` (even).
4. **Expand & update:** While `left >= 0`, `right < len(s)`, and `s[left] == s[right]`:
   - Compute `length = right - left + 1`.
   - If `length > best_length`, update `best_start = left` and `best_length = length`.
   - Move outward: `left -= 1`, `right += 1`.
5. **Finalize:** Return `s[best_start : best_start + best_length]`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single character (`s = "a"`): returns `"a"` immediately via initialization (`best_start = 0, best_length = 1`).
  - All identical characters (`s = "aaaa"`): hits the worst-case `O(n²)` expansion time and must return the full even-length string `"aaaa"`.
  - No palindrome longer than 1 (`s = "abcd"`): returns any single character (e.g. `"a"`).
  - Case sensitivity (`s = "aA"`): `'a' != 'A'`, so the longest palindrome has length `1`, not `2`.
- **Implementation traps:**
  - **Updating after the loop with stale pointers:** If you compute length *after* the `while` loop exits, `left` and `right` have already stepped one position too far (`left + 1` to `right - 1`), so the length is `right - left - 1`, not `right - left + 1`. Updating inside the loop avoids this off-by-one bug.
  - **Slicing inside the inner loop:** Calling `s[left:right + 1]` on every expansion degrades practical runtime and allocates unnecessary copies; store `(best_start, best_length)` as integers and slice once at return.
  - **DP loop direction (if using the 2D table variant):** `dp[i][j]` depends on `dp[i + 1][j - 1]`, so `i` must iterate downward (`n - 1` down to `0`) while `j` iterates upward (`i` to `n - 1`).

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `647. Palindromic Substrings` | `run 647` | Uses the exact same `(i, i)` and `(i, i + 1)` center expansion, but counts every valid expansion instead of tracking the maximum length. |
| `516. Longest Palindromic Subsequence` | Not in repo | Removes the contiguity requirement, so center expansion no longer works and you must use 2D interval DP. |
| `131. Palindrome Partitioning` | `run 131` | Splits a string into palindromic substrings via backtracking, often pairing palindrome DP precomputation with DFS. |
| `125. Valid Palindrome` | `run 125` | Uses inward two pointers from both ends to test one whole string rather than expanding outward from every possible center. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why are there `2n - 1` centers in a string of length `n`, and what fails if you only check `(i, i)`?
2. Why does updating `(best_start, best_length)` inside the `while` loop prevent a classic off-by-one error compared to computing the span after the loop terminates?
3. How does center expansion achieve `O(1)` auxiliary space while solving the same recurrence as the `O(n²)`-space DP table?

</details>
