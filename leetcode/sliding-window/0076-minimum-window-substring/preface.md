# Preface: 76. Minimum Window Substring

> **Topic:** `sliding-window` · **Difficulty:** Hard · **Core Pattern:** Shrinkable Sliding Window + Deficit Counter

---

## 1. Prerequisites & Core Concepts

### Shrinkable Sliding Window (Expand-Until-Valid, Shrink-While-Valid)
- **What it is:** A two-pointer window `[left, right]` that alternates between two phases: **expanding `right`** until the window satisfies a covering constraint, then **shrinking `left`** as far as possible while the window stays valid to tighten the minimum length.
- **How it works:** Once `[left, right]` covers all required characters, any further expansion from the same `left` can only produce a longer substring. Therefore, the shortest valid window ending at `right` is found by advancing `left` greedily until validity is about to break. Since neither pointer ever retreats, both traverse `s` at most once.
- **Key operations & costs:**
  - Total `right` advances: `m = len(s)`
  - Total `left` advances across the *entire* algorithm: at most `m`
  - Amortized work per character: `O(1)` → total time `O(m + n)`

### Signed Deficit Counter (`Counter` + `missing` Scalar)
- **What it is:** A single frequency map `deficit` initialized from `t`, paired with an integer `missing = len(t)` tracking how many total required character instances are still uncovered.
- **How it works:** Instead of maintaining two separate frequency maps (`need` and `have`) and checking all 52 letters each step, every character's entry in `deficit` encodes its exact status:
  - `deficit[c] > 0`: the window still **needs** this many more copies of `c`.
  - `deficit[c] == 0`: the window has the **exact** required count of `c` (or `c` wasn't needed and isn't in the window).
  - `deficit[c] < 0`: the window holds a **surplus** of `-deficit[c]` extra copies of `c` (including all characters not in `t`, which drop below `0` on entry and climb back to `0` on exit).
- **Key operations & costs:**
  - Build `deficit = Counter(t)`: `O(n)` where `n = len(t)`
  - Include/exclude one character and update `missing`: `O(1)`
  - Space: `O(A)` where `A <= 52` (uppercase + lowercase English letters)
- **Python toolkit:**
```python
from collections import Counter
```
  - `Counter(t)` creates the initial positive counts for every character in `t`.
  - Accessing or updating a character not in `t` (e.g. `deficit['D'] -= 1`) automatically starts from `0` and goes negative (`-1`), so you never need `if char in target` guards.
  - Slicing `s[best_start : best_start + best_length]` only **once at the very end** avoids `O(m²)` substring copying inside the loop.

---

## 2. Problem Reframing
- **In plain English:** Given two strings `s` and `t`, find the shortest contiguous substring of `s` that contains every character of `t` at least as many times as it appears in `t` (case-sensitive). Extra characters inside the window are fine.
- **Input → Output:** Given `s: str` and `t: str`, return the shortest covering substring of `s`, or `""` if no substring of `s` covers all of `t`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "shortest contiguous substring" + "contains all characters of `t`, including their multiplicities" | Shrinkable sliding window minimizing `right - left + 1` subject to a multiset covering invariant |
| `1 <= m, n <= 10^5` and follow-up `O(m + n)` | Rules out `O(m²)` all-substrings search and `O(m * A)` full-map comparisons; demands `O(1)` incremental validity tracking |
| "Uppercase and lowercase letters are different" | Case-sensitive keys in `Counter` (alphabet size `A <= 52`, constant auxiliary space) |
| Return the actual substring, not just its length | Track `(best_start, best_length)` as integers during the scan and slice once at the end |

**What this rules out:**
- **Fixed-size sliding window:** Valid windows can contain arbitrary junk characters between matches, so the window length is variable.
- **Sorting or subsequence matching:** Contiguity is mandatory, so characters cannot be reordered or skipped.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:**
  1. *Brute force:* For every start index `i`, scan `j` forward until all characters of `t` are covered, then stop and try `i + 1`.
  2. *Slicing inside the inner loop:* Storing `best = s[left : right + 1]` every time a shorter window is found.
  3. *Resetting `left = right` after finding a valid window:* Trying to jump past the whole valid window to search for another.
- **Counterexample / Bottleneck:**
  - *Brute force bottleneck:* On `s = "x" * 100000 + "a"`, `t = "a"`, every start index scans all the way to the end → `O(m²)` (~5 × 10⁹ operations).
  - *Jumping `left` past a valid window fails on:* `s = "ADOBECODEBANC"`, `t = "ABC"`.
    - First valid window is `"ADOBEC"` (`[0..5]`), and the next valid window starts at index `9` (`"BANC"`). On `s = "ABBC"`, `t = "ABC"`, the first valid window is `[0..3]` (`"ABBC"`); if you blindly jumped past index `0` without single-step shrinking, or on `s = "AXXBC"`, if you only checked non-overlapping windows, you miss overlapping valid windows like `"CBA"` inside `"ABCBAC"`.
  - *Ignoring multiplicities fails on:* `s = "a"`, `t = "aa"` (Example 3)—a `set` check says `'a'` is present and wrongly returns `"a"` instead of `""`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** A character entering the window reduces `missing` **only if it was actually still needed** (`deficit[char] > 0`). Symmetrically, a character leaving the window increases `missing` **only if removing it creates a genuine shortfall** (`deficit[old] > 0` *after* incrementing). Surplus copies and irrelevant letters simply fluctuate in `<= 0` territory without ever changing `missing`.
- **State / Invariant:**
  - `deficit[c]`: `(count of c in t) - (count of c in s[left..right])`.
  - `missing`: `sum(max(0, deficit[c]) for all c)` — the exact count of still-unmatched slots of `t`.
  - The window `s[left..right]` is valid **if and only if** `missing == 0`.
  - `(best_start, best_length)`: start and length of the shortest valid window seen so far (`best_length` starts at `len(s) + 1` as an impossible sentinel).
- **Transition / Progression:**
  - **Expand (`right` step):** Check `if deficit[char] > 0: missing -= 1`, then decrement `deficit[char] -= 1`. (Order matters: test *before* decrementing!)
  - **Shrink (`while missing == 0`):**
    - Current window `[left, right]` is guaranteed valid → update `(best_start, best_length)` if `right - left + 1 < best_length`.
    - Pop `old = s[left]`: increment `deficit[old] += 1`, then check `if deficit[old] > 0: missing += 1`, then advance `left += 1`. (Order matters: increment *before* testing!)

---

## 6. Visual Dry Run
Input: `s = "ADOBECODEBANC"`, `t = "ABC"` (Example 1).
Initially: `deficit = {A:1, B:1, C:1}`, `missing = 3`, `left = 0`, `best = (0, 14)`.

```text
idx:  0 1 2 3 4 5 6 7 8 9 10 11 12
chr:  A D O B E C O D E B  A  N  C

r  | chr | deficit[chr] change | missing | Shrink loop (while missing == 0)                     | best
---+-----+---------------------+---------+------------------------------------------------------+-------
0  | 'A' |  1 ->  0  (needed!) |    2    | -                                                    | (0,14)
1  | 'D' |  0 -> -1            |    2    | -                                                    | (0,14)
2  | 'O' |  0 -> -1            |    2    | -                                                    | (0,14)
3  | 'B' |  1 ->  0  (needed!) |    1    | -                                                    | (0,14)
4  | 'E' |  0 -> -1            |    1    | -                                                    | (0,14)
5  | 'C' |  1 ->  0  (needed!) |    0    | [0..5] "ADOBEC" len=6 -> best=(0,6)                  | (0,6)
   |     |                     |         |   pop s[0]='A': def[A]:0->1 (>0) -> missing=1, l=1   |
6  | 'O' | -1 -> -2            |    1    | -                                                    | (0,6)
7  | 'D' | -1 -> -2            |    1    | -                                                    | (0,6)
8  | 'E' | -1 -> -2            |    1    | -                                                    | (0,6)
9  | 'B' |  0 -> -1  (surplus!)|    1    | -  (note: B is now in surplus at -1)                 | (0,6)
10 | 'A' |  1 ->  0  (needed!) |    0    | [1..10] len=10; pop D,O,B(def[B]:-1->0, still valid!)| (0,6)
   |     |                     |         |   pop E; [5..10] "CODEBA" len=6                      |
   |     |                     |         |   pop s[5]='C': def[C]:0->1 (>0) -> missing=1, l=6   |
11 | 'N' |  0 -> -1            |    1    | -                                                    | (0,6)
12 | 'C' |  1 ->  0  (needed!) |    0    | [6..12] len=7; pop O,D; [8..12] "EBANC" -> best=(8,5)|
   |     |                     |         |   pop E; [9..12] "BANC" len=4 -> best=(9,4)          | (9,4)
   |     |                     |         |   pop s[9]='B': def[B]:0->1 (>0) -> missing=1, l=10  |

Final slice: s[9 : 9 + 4] = "BANC"
```

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Build `deficit = Counter(t)` and `missing = len(t)`.
   - Set `left = 0`, `best_start = 0`, and `best_length = len(s) + 1`.
2. **Main loop (expand right):** Iterate `right, char` over `enumerate(s)`:
   - If `deficit[char] > 0`, decrement `missing`.
   - Decrement `deficit[char]` by `1`.
3. **Inner loop (shrink while valid):** While `missing == 0`:
   - If `right - left + 1 < best_length`, update `best_start = left` and `best_length = right - left + 1`.
   - Let `old = s[left]`; increment `deficit[old]` by `1`.
   - If `deficit[old] > 0`, increment `missing`.
   - Advance `left += 1`.
4. **Finalize:** If `best_length > len(s)`, return `""`; otherwise return `s[best_start : best_start + best_length]`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `len(t) > len(s)` (e.g., `s = "a", t = "aa"`) → `missing` never hits `0`, `best_length` stays `len(s) + 1`, returns `""`.
  - Entire string required (`s = "a", t = "a"` or `s = "ab", t = "ba"`) → `best_length == len(s)` must be accepted; initializing sentinel to `len(s) + 1` (not `len(s)`) ensures this works.
  - Duplicate letters in `t` (e.g., `t = "AABC"`) → `missing` starts at `len(t) = 4`, *not* `len(deficit) = 3`.
  - Case sensitivity (`s = "aB", t = "Ab"`) → returns `""`.
- **Implementation traps:**
  - **Checking `deficit[char]` in the wrong order:** Decrementing `deficit[char]` *before* testing `> 0` misses the last needed copy (when `1` becomes `0`); similarly, testing `deficit[old] > 0` *before* incrementing misses when `0` becomes `1`.
  - **Initializing `missing = len(deficit)` with the `> 0` rule:** That mixes "distinct characters" with "total character slots." Either use `missing = len(t)` with `> 0` transitions, or track `formed == len(deficit)` with exact-equality (`== 0`) transitions—never mix the two.
  - **Slicing inside the `while` loop:** Copying substrings on every improvement can degrade worst-case time to `O(m²)` instead of `O(m + n)`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `567. Permutation in String` | `run 567` | Uses the same frequency-deficit concept, but restricts the window to fixed length `len(t)` (no extra characters allowed). |
| `438. Find All Anagrams in a String` | Not in repo | Fixed-length version that collects all valid starting indices rather than finding the shortest variable window. |
| `30. Substring with Concatenation of All Words` | Not in repo | Lifts multiset window matching from single characters to fixed-width words across `w` modulo offsets. |
| `209. Minimum Size Subarray Sum` | Not in repo | Same "expand until valid, shrink while valid to minimize length" template, replacing the `Counter` deficit with a numeric running sum. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. In the signed `deficit` map, what do positive, zero, and negative values mean for a character `c`?
2. Why does the expand step test `deficit[char] > 0` *before* decrementing, while the shrink step increments `deficit[old]` *before* testing `> 0`?
3. Why does tracking `(best_start, best_length)` matter for achieving the `O(m + n)` follow-up complexity?

</details>
