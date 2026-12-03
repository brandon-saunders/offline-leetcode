# Preface: 3. Longest Substring Without Repeating Characters

> **Topic:** `sliding-window` · **Difficulty:** Medium · **Core Pattern:** Sliding Window + Last-Seen Hash Map

---

## 1. Prerequisites & Core Concepts

### Sliding Window (Variable-Size, Monotonic Two Pointers)
- **What it is:** A contiguous subrange `[left, right]` bounded by two indices that both move only forward across a sequence. Instead of recomputing properties from scratch for every starting index, you incrementally update state as `right` expands and `left` shrinks.
- **How it works:** When adding `s[right]` violates the window's validity rule (here, a duplicate character appears), `left` advances just enough to restore validity. Because `left` never moves backward, each index is touched at most a constant number of times, collapsing an `O(n²)` all-substrings search into `O(n)`.
- **Key operations & costs:**
  - Expand right endpoint (`right += 1`): `O(1)`
  - Advance left endpoint to restore uniqueness: `O(1)` with direct jump (or `O(1)` amortized with step-by-step shrink)
  - Window length calculation (`right - left + 1`): `O(1)`

### Hash Map for Direct Index Jumps
- **What it is:** A dictionary mapping each seen character to its **most recent index** in `s` (`char -> index`).
- **How it works:** Rather than maintaining a `set` and stepping `left` one character at a time while deleting elements until the duplicate exits, storing the last seen index lets `left` jump directly to `last[char] + 1` in a single `O(1)` operation—provided that previous occurrence actually lies inside the current window (`>= left`).
- **Key operations & costs:**
  - Lookup last index (`last.get(char, -1)`): `O(1)` average
  - Update latest index (`last[char] = right`): `O(1)` average
  - Space: `O(min(n, A))` where `A` is the alphabet size (ASCII / Unicode character set)
- **Python toolkit:**
  This problem uses Python built-ins only—no standard-library imports are required.
  - `dict` (`last = {}`): maps any hashable character (letters, digits, symbols, spaces) to its most recent index.
  - `last.get(char, -1)`: returns `-1` for unseen characters so `last.get(char, -1) + 1 == 0`, unifying the "seen" and "unseen" branches without an `if char in last` check.
  - `enumerate(s)`: yields `(right, char)` cleanly in one pass without manual index arithmetic.

---

## 2. Problem Reframing
- **In plain English:** Find the length of the longest contiguous slice of a string `s` in which every character appears at most once. You cannot skip characters (subsequences do not count).
- **Input → Output:** Given a string `s` (possibly empty, containing any ASCII letters, digits, symbols, or spaces), return a single non-negative integer representing the maximum valid substring length (`0` if `s` is empty).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "contiguous substring" + "greatest length" | Variable-size sliding window optimizing window length `[left, right]` |
| `0 <= len(s) <= 10^5` | Eliminates `O(n²)` nested loops (~10¹⁰ ops); targets `O(n)` time |
| "no character occurs twice" | Monotonic validity: if `[left, right]` has a duplicate, no longer extension starting at `left` can be valid, so `left` can safely advance |
| Arbitrary ASCII characters (letters, digits, symbols, spaces) | Use a hash map (`dict`) rather than a fixed 26-slot array |

**What this rules out:**
- **Dynamic programming over subsequences:** Substrings must be contiguous, so skipping characters is illegal and 2D DP is unnecessary.
- **Fixed-size sliding window:** The answer length is unknown upfront and varies across the string.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:**
  1. *Brute force:* For every starting index `i`, scan `j` forward with a `seen` set until hitting a repeat.
  2. *Greedy reset:* Keep a `seen` set, and when a duplicate appears at `right`, clear the entire set and restart the window at `right`.
- **Counterexample / Bottleneck:**
  - *Brute force bottleneck:* On a string of `10^5` distinct or long non-repeating segments, nested loops inspect `O(n²)` substrings (or `O(n * A)` worst-case inner work).
  - *Greedy reset fails on `"dvdf"`* (or `"abba"` / `"pwwkew"`):
    - On `"dvdf"`: at `right = 2` (`'d'`), clearing the window and starting at index `2` gives `"df"` (length `2`), missing `"vdf"` (length `3`) which keeps `'v'` from before the second `'d'`.
  - *Unclamped jump fails on `"abba"`*:
    - At `right = 2` (`'b'`), `left` jumps to `2`. At `right = 3` (`'a'`), `last['a']` is `0` (stale—outside the window!). Setting `left = last['a'] + 1 = 1` moves `left` **backward**, illegally re-introducing the duplicate `'b'`s and returning `3` instead of `2`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** For any fixed right endpoint `right`, the longest valid substring ending at `right` starts immediately after the **most recent duplicate** anywhere inside the current window. You never need to test any earlier start index for future `right` positions either, because any duplicate pair inside `[0, right]` would still be duplicated inside `[0, right + 1]`.
- **State / Invariant:**
  - `last[c]`: the largest index `< right` where character `c` appeared (updated to `right` each step).
  - `left`: the smallest index such that `s[left..right]` contains **all distinct characters**.
  - `best`: the maximum value of `right - left + 1` observed across all processed right endpoints.
- **Transition / Progression:**
  - Before including `char = s[right]`, compute `left = max(left, last.get(char, -1) + 1)`. The `max` is the crucial guard: if `last[char] < left`, that occurrence already exited the window and must be ignored.
  - Record `last[char] = right`, then update `best = max(best, right - left + 1)`.
  - Because `right` sweeps left-to-right from `0` to `n - 1` and `left` only moves right, every valid maximal window is measured exactly when its right endpoint is reached.

---

## 6. Visual Dry Run
Input: `s = "abcabcbb"` (Example 1) and a subtle stale-entry check on `"abba"`.

```text
s = "a b c a b c b b"
idx  0 1 2 3 4 5 6 7

Step | right | char | last.get(char,-1)+1 | left (max) | Window [left..right] | len | best
-----+-------+------+---------------------+------------+----------------------+-----+-----
init |   -   |  -   |          -          |     0      | ""                   |  0  |  0
  1  |   0   | 'a'  |  -1 + 1 = 0         |     0      | "a"                  |  1  |  1
  2  |   1   | 'b'  |  -1 + 1 = 0         |     0      | "ab"                 |  2  |  2
  3  |   2   | 'c'  |  -1 + 1 = 0         |     0      | "abc"                |  3  |  3
  4  |   3   | 'a'  |   0 + 1 = 1  (>0)   |     1      | "bca"  (dropped 'a') |  3  |  3
  5  |   4   | 'b'  |   1 + 1 = 2  (>1)   |     2      | "cab"  (dropped 'b') |  3  |  3
  6  |   5   | 'c'  |   2 + 1 = 3  (>2)   |     3      | "abc"  (dropped 'c') |  3  |  3
  7  |   6   | 'b'  |   4 + 1 = 5  (>3)   |     5      | "cb"   (jumped past) |  2  |  3
  8  |   7   | 'b'  |   6 + 1 = 7  (>5)   |     7      | "b"                  |  1  |  3

Stale-entry guard check on s = "abba":
  r=0 'a': left=0, last={'a':0}, win="a"  (best=1)
  r=1 'b': left=0, last={'a':0,'b':1}, win="ab" (best=2)
  r=2 'b': left=max(0, 1+1)=2, last={'a':0,'b':2}, win="b" (best=2)
  r=3 'a': last['a']+1 = 1, BUT left=max(2, 1)=2! <-- prevents moving backward
           win="ba" (len=2, best=2)
```

---

## 7. Implementation Blueprint
1. **Initialize:** Create an empty dictionary `last` (`char -> latest index`), set `left = 0`, and set `best = 0`.
2. **Main loop:** Iterate `right, char` over `enumerate(s)` from left to right.
3. **Update / Transition:**
   - Advance `left` to `max(left, last.get(char, -1) + 1)` so any duplicate inside `[left, right]` is excluded while stale entries before `left` are ignored.
   - Update `last[char] = right`.
   - Update `best = max(best, right - left + 1)`.
4. **Finalize:** Return `best` (naturally returns `0` when `s` is empty because the loop runs zero times).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Empty string `""` → must return `0` (initializing `best = 0` handles this cleanly).
  - Single character `"x"` or single space `" "` → must return `1`.
  - All identical characters `"bbbbb"` → `left` equals `right` at every step after index `0`, returning `1`.
  - All unique characters `"abcdef"` → `left` stays `0`, returning `len(s)`.
- **Implementation traps:**
  - **Moving `left` backward:** Writing `left = last[char] + 1` instead of `left = max(left, last[char] + 1)` breaks on `"abba"` because `last` still holds stale indices from before `left`.
  - **Updating `last[char]` before reading it:** Overwriting `last[char] = right` first causes `left` to jump to `right + 1`, collapsing the window to length `0`.
  - **Assuming only lowercase letters:** Using `ord(c) - ord('a')` crashes on uppercase letters, digits, punctuation, or spaces; use a `dict` (or full ASCII table if constrained).

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `340. Longest Substring with At Most K Distinct Characters` | Not in repo | Same variable-size longest-substring window, but allows repeats and shrinks using a frequency map when distinct count exceeds `k`. |
| `424. Longest Repeating Character Replacement` | `run 424` | Longest-window scan over a string, replacing the "all unique" invariant with `window_len - max_freq <= k`. |
| `76. Minimum Window Substring` | `run 76` | Dual objective: finds the *shortest* valid window covering a target multiset rather than the *longest* window with unique chars. |
| `2461. Maximum Sum of Distinct Subarrays With Length K` | Not in repo | Combines the same uniqueness invariant with a *fixed* window size `k` and a running sum. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why must we write `left = max(left, last.get(char, -1) + 1)` instead of `left = last[char] + 1`? Give a 4-character counterexample.
2. What breaks if you update `last[char] = right` *before* updating `left`?
3. Why is the space complexity written as `O(min(n, A))` rather than simply `O(n)`?

</details>
