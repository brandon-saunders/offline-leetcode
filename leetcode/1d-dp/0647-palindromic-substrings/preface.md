# Preface: 647. Palindromic Substrings

> **Topic:** `1d-dp` · **Difficulty:** Medium · **Core Pattern:** Expand Around Center

---

## 1. Prerequisites & Core Concepts
### Center Expansion (Two Pointers Moving Outward)
- **What it is:** A palindrome is symmetric around a midpoint. Instead of picking two endpoints `(i, j)` and verifying symmetry inward, you pick the center first and walk two pointers `left` and `right` outward one character at a time.
- **How it works:** Every palindrome has one of two center types:
  - **Odd-length centers** sit on a single character `(i, i)` (e.g., `"b"` inside `"aba"`).
  - **Even-length centers** sit on the gap between two adjacent characters `(i, i + 1)` (e.g., between the two `"b"`s in `"abba"`).
  Because `s[left..right]` can only be a palindrome if its inner substring `s[left+1..right-1]` is already a palindrome, the first mismatch immediately kills all longer substrings sharing that center.
- **Key operations & costs:**
  - Number of centers for length `n`: `2n - 1` (or `2n` if looping `(i, i)` and `(i, i + 1)` for all `i`, where the final `(n - 1, n)` exits immediately)
  - Max expansion per center: `O(n)`
  - Total time: `O(n²)` · Auxiliary space: `O(1)`
- **Python toolkit:** This optimal solution uses only Python built-ins (`range`, `len`, string indexing, and tuple iteration) — no standard-library imports are needed.
  - Pair both center types cleanly in one inner loop: iterate `(left, right)` over `((center, center), (center, center + 1))` to avoid duplicating the `while` expansion logic.
  - Guard bounds before indexing (`left >= 0 and right < len(s)`) so short-circuit evaluation prevents `IndexError` when `center == len(s) - 1` produces `right == len(s)`.

### Palindrome Substructure (2D DP Connection)
- **What it is:** A substring `s[i..j]` is a palindrome if and only if `s[i] == s[j]` and either `j - i <= 2` (length 1, 2, or 3) or `s[i+1..j-1]` is a palindrome.
- **How it works:** Center expansion is the `O(1)`-space traversal of the exact same dependency chains as a 2D DP table `dp[i][j]` — each center traces one anti-diagonal outward instead of storing the full `n × n` boolean grid.

---

## 2. Problem Reframing
- **In plain English:** Given a string `s`, count how many contiguous, nonempty slices `s[i..j]` read the same forward and backward. Duplicate text at different index ranges counts separately, and every single character counts as a length-1 palindrome.
- **Input → Output:** A lowercase string `s` (`1 <= len(s) <= 1000`) → a single integer `>= len(s)` representing the total count of palindromic substrings.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "palindromic **substrings**" (contiguous, symmetric) | Symmetry radiates from a center; expanding outward avoids re-checking inner characters. |
| `1 <= s.length <= 1000` | `O(n²)` (~5 × 10⁵ operations) passes comfortably; `O(n³)` (~1.7 × 10⁸ operations) is slow or risky. |
| "Count occurrences by their positions" | No deduplication set needed — every distinct `(left, right)` match found during expansion is unique and can simply increment an integer counter. |

**What this rules out:**
- **Sliding window:** Palindromicity is not monotonic — adding a character on the right can turn a non-palindrome (`"ab"`) into a palindrome (`"aba"`), so you cannot safely shrink the left pointer.
- **Hash set of seen substrings:** Identical text at different positions must be counted separately, so storing substring strings wastes time and gives the wrong count if deduplicated.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Enumerate every `(i, j)` pair with `0 <= i < j <= n`, slice `sub = s[i:j]`, and test `sub == sub[::-1]`.
- **Counterexample / Bottleneck:** There are `n(n + 1) / 2` substrings, and slicing + reversing each takes `O(n)` time and space. For `n = 1000` on `"a" * 1000`, that copies and compares roughly `n³ / 6 ≈ 1.67 × 10⁸` characters. A second common trap when switching to center expansion is checking only single-character centers `(i, i)`: on `s = "aaa"`, odd-only expansion finds three `"a"`s and one `"aaa"` (`4`), completely missing the two even-length `"aa"` substrings (true answer: `6`).

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Every palindromic substring `s[left..right]` has a **unique** center `(left + right) / 2`. Therefore, iterating over every possible center and expanding outward visits every palindromic substring in `s` **exactly once**, with zero overlap and zero extra storage.
- **State / Invariant:**
  - `center` fixes the midpoint currently being expanded.
  - At the start of each successful iteration of the `while` loop, the inner substring `s[left+1..right-1]` is guaranteed to be a palindrome (vacuously true on the first iteration). Thus checking only the two boundary characters `s[left] == s[right]` is sufficient to confirm `s[left..right]` is a palindrome in `O(1)`.
  - `count` equals the exact number of palindromic substrings discovered across all centers processed so far.
- **Transition / Progression:** On each match, increment `count`, move `left -= 1`, and `right += 1`. On the first mismatch or out-of-bounds index, terminate expansion for that center immediately — no wider substring around this center can be symmetric.

---

## 6. Visual Dry Run
Trace on Example 2: `s = "aaa"` (`n = 3`)

```text
Index:   0   1   2
Chars:   a   a   a

center | type | (left, right) | s[left] == s[right]? | Palindrome | count
-------+------+---------------+----------------------+------------+------
  0    | odd  | (0, 0)        | 'a' == 'a'  (match)  | "a"   [0:1]|   1
       |      | (-1, 1)       | out of bounds -> stop|            |
       | even | (0, 1)        | 'a' == 'a'  (match)  | "aa"  [0:2]|   2
       |      | (-1, 2)       | out of bounds -> stop|            |
-------+------+---------------+----------------------+------------+------
  1    | odd  | (1, 1)        | 'a' == 'a'  (match)  | "a"   [1:2]|   3
       |      | (0, 2)        | 'a' == 'a'  (match)  | "aaa" [0:3]|   4  <-- reuses inner "a"
       |      | (-1, 3)       | out of bounds -> stop|            |
       | even | (1, 2)        | 'a' == 'a'  (match)  | "aa"  [1:3]|   5
       |      | (0, 3)        | out of bounds -> stop|            |
-------+------+---------------+----------------------+------------+------
  2    | odd  | (2, 2)        | 'a' == 'a'  (match)  | "a"   [2:3]|   6
       |      | (1, 3)        | out of bounds -> stop|            |
       | even | (2, 3)        | right == 3 -> stop   |            |

Final count = 6  ("a", "aa", "a", "aaa", "aa", "a")
```

---

## 7. Implementation Blueprint
1. **Initialize:** Set `count = 0` and cache `n = len(s)`.
2. **Outer loop (centers):** Iterate `center` from `0` to `n - 1`.
3. **Inner loop (odd & even parity):** For each `center`, run expansion twice: first with `(left, right) = (center, center)` and then with `(left, right) = (center, center + 1)`.
4. **Expand while valid:** While `left >= 0`, `right < n`, and `s[left] == s[right]`, increment `count`, decrement `left`, and increment `right`.
5. **Finalize:** Return `count`. *(Bonus note: for `n` up to `10⁵`, Manacher's algorithm achieves `O(n)` time and space by reusing mirrored radii across a `#`-delimited string.)*

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single character (`s = "a"`): odd center `(0, 0)` adds `1`; even center `(0, 1)` stops immediately on `right < n` → returns `1`.
  - All identical characters (`s = "aaaa"`): hits the worst-case `O(n²)` expansion and returns `n(n + 1) / 2 = 10`.
  - All distinct characters (`s = "abc"`): every expansion stops after at most 1 step, running in `O(n)` actual time and returning `len(s)`.
- **Implementation traps:**
  - **Forgetting even-length centers:** Missing `(center, center + 1)` silently skips every even palindrome (`"aa"`, `"abba"`).
  - **Checking `s[left] == s[right]` before bounds:** Raises `IndexError` when `right == n` (especially on the final even center `(n - 1, n)`).
  - **Counting outside the `while` loop:** Unlike Longest Palindromic Substring (which records the final bounds *after* the loop exits), here every valid step *inside* the loop is a distinct palindrome and must increment `count`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `5. Longest Palindromic Substring` | `run 5` | Uses the exact same odd/even center expansion, but tracks the widest `(start, end)` bounds instead of counting every match. |
| `516. Longest Palindromic Subsequence` | Not in repo | Removes the contiguity requirement (subsequence vs. substring), breaking center expansion and requiring 2D interval DP. |
| `131. Palindrome Partitioning` | `run 131` | Uses palindromic substring checks (or the equivalent 2D DP table) as validity predicates while backtracking over string cuts. |
| `125. Valid Palindrome` | `run 125` | Verifies a single string from outside in with two pointers — the reverse direction of expanding outward from a center. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why are there `2n - 1` meaningful centers in a string of length `n`, and how do you represent both parities with `(left, right)`?
2. Why does expanding from each center guarantee that no palindromic substring is double-counted or missed?
3. If `s = "aaa"` has all identical characters, why does center expansion take `O(n²)` time, and how does the 2D DP table compare in space?

</details>
