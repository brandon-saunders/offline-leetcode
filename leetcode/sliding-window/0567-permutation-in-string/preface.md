# Preface: 567. Permutation in String

> **Topic:** `sliding-window` · **Difficulty:** Medium · **Core Pattern:** Fixed-Size Sliding Window + 26-Slot Frequency Array

---

## 1. Prerequisites & Core Concepts

### Fixed-Size Sliding Window
- **What it is:** A contiguous frame of fixed width `m = len(s1)` that slides across `s2` one position at a time, testing whether any length-`m` slice matches `s1`.
- **How it works:** Adjacent length-`m` slices in `s2` overlap in `m - 1` positions. Updating the window on each shift requires only two `O(1)` edits — adding `s2[right]` on the right and removing `s2[right - m]` on the left — instead of rescanning all `m` characters.
- **Key operations & costs:**
  - Slide one position (one increment + one decrement): `O(1)`
  - Total shifts across `s2` of length `n`: at most `n` (with early exit as soon as a match is found).

### 26-Slot Frequency Array (Permutation Signature)
- **What it is:** A 26-integer list counting occurrences of `'a'..'z'` inside a string or window.
- **How it works:** A substring of `s2` is a permutation of `s1` **if and only if** it has length `len(s1)` and the exact same frequency for every letter `'a'..'z'`. Because the alphabet is bounded at 26 lowercase letters, checking array equality `window == target` costs at most 26 comparisons (`O(1)`).
- **Key operations & costs:**
  - Build `target` from `s1`: `O(m)` time, `O(1)` space
  - Slide and compare across `s2`: `O(26 * n) = O(n)` time, `O(1)` space
  - Overall: `O(n + m)` time and `O(1)` auxiliary space.
- **Python toolkit:**
  - Uses Python built-ins only (`list`, `ord`, `enumerate`, `len`) — no standard-library imports are required.
  - Initialize frequency tables with `[0] * 26` and map each lowercase character with `ord(char) - ord("a")`.
  - Using lists instead of `dict` lets you compare `window == target` directly without deleting zero-count keys.

---

## 2. Problem Reframing
- **In plain English:** Decide whether `s2` contains *any* contiguous substring of length `len(s1)` made from the exact same multiset of characters as `s1` (in any order).
- **Input → Output:** Given two lowercase strings `s1` (the pattern) and `s2` (the haystack), return `True` if at least one contiguous substring of `s2` is a permutation of `s1`, and `False` otherwise (including whenever `len(s1) > len(s2)`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "contiguous substring of `s2` is a permutation of `s1`" | Exact-length (`len(s1)`) sliding window matching character multiplicities |
| "matching characters cannot be separated by skipped positions" | Contiguous subarray/substring -> sliding window (not subsequence matching) |
| "Return `True` if some ..." | Decision problem -> short-circuit and return `True` on the very first matching window |
| `1 <= len(s1), len(s2) <= 10^4`, lowercase English letters | `O(n * m log m)` sorting per window is too slow; 26-slot sliding window runs in `O(n + m)` time and `O(1)` space |

**What this rules out:**
- **Global frequency containment (`Counter(s1) <= Counter(s2)`):** Checks only whether `s1` is a *subsequence* (rearranged with gaps allowed), ignoring the contiguity requirement.
- **Generating all permutations of `s1`:** Even for `len(s1) = 15`, `15! > 1.3 * 10^12` permutations blow up factorially.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either check whether `s2` has enough of every character in `s1` overall, or extract every substring of length `len(s1)` from `s2` and compare `sorted(sub) == sorted(s1)`.
- **Counterexample / Bottleneck:**
  - *Global frequency check (wrong answer):* On `s1 = "ab", s2 = "eidboaoo"` (Example 2), `s2` contains both `'a'` and `'b'`, yet they are separated by `'o'`. No length-2 contiguous slice contains both, so the answer is `False`.
  - *Sorting every slice (bottleneck):* On `len(s1) = 5000, len(s2) = 10000`, sorting `5,001` slices of length `5,000` takes `O(n * m log m)` (~3 * 10^8 character comparisons plus `5,001` substring copies), whereas incremental sliding updates touch only 2 slots per step.
  - *Swapping `s1` and `s2`:* Unlike symmetric anagram checks, this problem is **asymmetric** — `s1` is the fixed-length pattern and `s2` is the string being searched.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Checking whether a length-`m` substring is a permutation of `s1` never requires enumerating arrangements or sorting; it reduces to testing equality of two 26-element frequency vectors. As the length-`m` window slides across `s2`, maintaining the window's frequency vector costs only two array updates per character (`+1` for incoming, `-1` for outgoing).
- **State / Invariant:**
  - `target` stores the exact letter counts of `s1`.
  - After processing index `right` of `s2`:
    - While `right < size - 1`, `window` holds the counts of the prefix `s2[0 : right + 1]`.
    - Once `right >= size - 1`, `window` holds the **exact** letter counts of the contiguous slice `s2[right - size + 1 : right + 1]` of length `size = len(s1)`.
- **Transition / Progression:** Advance `right` from `0` to `len(s2) - 1`. Increment `window` for `s2[right]`. Whenever `right >= size`, decrement `window` for the departing character `s2[right - size]`. Once `right >= size - 1`, test `window == target`; return `True` immediately on a match, or `False` after the loop ends.

---

## 6. Visual Dry Run
Input: `s1 = "ab", s2 = "eidbaooo"` (`size = 2`, `target = {a:1, b:1}`)

```text
right | add | drop (R>=2) | Window [L..R] | Non-zero window counts | window == target?
------+-----+-------------+---------------+------------------------+------------------
  0   | 'e' | -           | [0..0] "e"    | {e:1}                  | not full (R < 1)
  1   | 'i' | -           | [0..1] "ei"   | {e:1, i:1}             | no
  2   | 'd' | s2[0]='e'   | [1..2] "id"   | {d:1, i:1}             | no
  3   | 'b' | s2[1]='i'   | [2..3] "db"   | {b:1, d:1}             | no
  4   | 'a' | s2[2]='d'   | [3..4] "ba"   | {a:1, b:1}             | YES -> return True*
```

*Key decision at `right = 4`:* Adding `'a'` and evicting `s2[4 - 2] = 'd'` updates `window` to `{a:1, b:1}`, which equals `target`. The scan short-circuits and returns `True` immediately without examining the remaining `"ooo"`.

Final output: `True`.

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Let `size = len(s1)`. If `size > len(s2)`, return `False` immediately.
   - Create `target = [0] * 26` and `window = [0] * 26`.
   - Count every character of `s1` into `target`.
2. **Main loop:** Iterate `right, char` over `enumerate(s2)`.
3. **Update / Transition:**
   - Increment `window[ord(char) - ord("a")]` by `1`.
   - If `right >= size`, decrement `window[ord(s2[right - size]) - ord("a")]` by `1`.
   - If `right >= size - 1` and `window == target`, return `True`.
4. **Finalize:** If the loop finishes without any window matching `target`, return `False`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `len(s1) > len(s2)`: Impossible to fit a length-`len(s1)` substring inside `s2`; return `False` early.
  - `len(s1) == len(s2)`: Reduces to testing whether `s1` and `s2` are anagrams; only `right = size - 1` runs the equality check.
  - `len(s1) == 1`: Checks whether the single letter `s1[0]` occurs anywhere in `s2`; at `right = 0`, `right >= 0` triggers immediately and `right >= 1` evicts the previous letter on each subsequent step.
  - **Repeated letters in `s1`** (e.g., `s1 = "aab", s2 = "abbaa"`): Frequency counts distinguish `"abb"` (`False` at `[0..2]`) from `"baa"` (`True` at `[2..4]`).
- **Implementation traps:**
  - **Confusing `s1` and `s2`:** Building `target` from `s2` or sliding over `s1` reverses the problem. Always remember: `s1` is the *pattern* (fixed width `size`), `s2` is the *text* being scanned.
  - **Checking `window == target` before evicting `s2[right - size]`:** For `right >= size`, the window temporarily contains `size + 1` characters until `s2[right - size]` is removed — always decrement *before* comparing.
  - **Evicting at `right >= size - 1` instead of `right >= size`:** At `right = size - 1`, `s2[0]` is still *inside* the first full window `[0 .. size - 1]`. Evicting early leaves only `size - 1` characters in `window`, so `window == target` can never be `True`!

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `438. Find All Anagrams in a String` | Not in repo | Direct sibling using the exact same fixed-size sliding window, but collects *every* matching start index into a list instead of returning `True` on the first match. |
| `242. Valid Anagram` | `run 242` | The static base case (`len(s1) == len(s2)`): compares two 26-slot frequency arrays once without sliding. |
| `76. Minimum Window Substring` | `run 76` | Relaxes exact length to a variable-size window that may contain extra characters, shifting the goal to finding the *shortest* covering substring. |
| `2461. Maximum Sum of Distinct Subarrays With Length K` | Not in repo | Another fixed-size sliding window that maintains incremental element frequencies on entry (`right`) and exit (`right - k`). |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does checking `Counter(s1) <= Counter(s2)` fail, and what minimal counterexample disproves it?
2. In the sliding loop over `s2`, why is the eviction condition `right >= len(s1)` while the match-check condition is `right >= len(s1) - 1`?
3. How could you eliminate even the 26-slot `window == target` comparison per step (useful if the alphabet size `|Σ|` were large instead of 26)?

</details>
