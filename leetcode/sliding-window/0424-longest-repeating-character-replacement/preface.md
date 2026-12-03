# Preface: 424. Longest Repeating Character Replacement

> **Topic:** `sliding-window` · **Difficulty:** Medium · **Core Pattern:** Non-Shrinking Sliding Window + Frequency Map

---

## 1. Prerequisites & Core Concepts

### Variable-Size Sliding Window (Non-Shrinking Optimization)
- **What it is:** A sliding window `[left, right]` whose width only ever stays the same or grows by `1` at each step, because we only care about the **maximum** achievable valid length.
- **How it works:** In a standard sliding window, you shrink `left` with a `while` loop until the current window is valid again. Here, if the current window exceeds the replacement budget, shifting `left` forward by just `1` keeps the window width equal to the best valid width found so far — you never need to inspect shorter windows because they cannot beat `best`.
- **Key operations & costs:**
  - Expand `right` by 1: `O(1)`
  - Check validity condition (`window_len - max_freq <= k`): `O(1)`
  - Slide `left` by at most 1: `O(1)`
  - Total runtime: `O(n)` single pass.

### Character Frequency Table & Historical `max_freq`
- **What it is:** A map `counts` tracking exact character counts inside `[left, right]`, paired with a scalar `max_freq` storing the highest single-character count observed in any window so far.
- **How it works:** To turn a window of length `L` into one repeated letter using the fewest changes, you always keep its most frequent letter and replace all other `L - max_freq` characters. Surprisingly, you never need to recompute `max_freq` when `left` moves right.
- **Key operations & costs:**
  - Update `counts[char]` and `max_freq`: `O(1)`
  - Space: `O(26) = O(1)` because `s` contains only uppercase English letters `'A'..'Z'`.
- **Python toolkit:**
  - Uses Python built-ins only (`dict`, `enumerate`, `max`) — no standard-library imports are needed.
  - Increment counts with `counts[char] = counts.get(char, 0) + 1` (or a 26-element list indexed by `ord(char) - ord("A")`).
  - Keep `max_freq` as a plain `int` updated via `max_freq = max(max_freq, counts[char])` — avoiding `max(counts.values())` keeps every iteration strictly `O(1)`.

---

## 2. Problem Reframing
- **In plain English:** Given a string of uppercase letters and a budget of at most `k` character edits, find the length of the longest contiguous substring that can be converted into a single repeating letter.
- **Input → Output:** Given `s` (`str`, uppercase `'A'..'Z'`) and `k` (`int`, `0 <= k <= len(s)`), return an integer representing the maximum achievable length of a single-letter contiguous substring. Since `len(s) >= 1`, the answer is always at least `1` (and at least `min(len(s), k + 1)`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "greatest length of a contiguous substring" | Sliding window over `[left, right]` maximizing `right - left + 1` |
| "replace at most `k` positions ... to be made entirely one letter" | A window of length `L` is feasible iff `L - (count of its majority letter) <= k` |
| `1 <= len(s) <= 10^5` | `O(n^2)` substring enumeration (`~5 * 10^9` checks) times out; need `O(n)` |
| "only uppercase English letters" | Alphabet size is fixed at 26 -> `O(1)` auxiliary space |

**What this rules out:**
- **Greedy run-merging from left to right:** Always extending the first character of a segment fails when a later character inside the window is actually the majority letter (e.g., `"ABBB", k = 1` should replace `'A'` with `'B'`, not `'B'` with `'A'`).
- **Two-pointer window without frequency counts:** Because the majority letter can change dynamically as the window slides, you must maintain per-letter frequencies across the current window.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either check every substring `[start, end]` in `O(n^2)`, or try a greedy pass that anchors on `s[left]` as the target letter and counts mismatches against `s[left]`.
- **Counterexample / Bottleneck:**
  - *Anchoring on `s[left]` (wrong answer):* On `s = "ABBB", k = 1`, anchoring on `s[0] = 'A'` sees two `'B'`s by index 2, exceeding `k = 1`, and caps the substring starting at `0` at length `2` (`"AB"`). In reality, `"ABBB"` has length `4` by flipping the single `'A'` to `'B'`! The optimal target letter for a window is *always* its most frequent character, not its leftmost one.
  - *Quadratic scan (TLE):* Checking every `(start, end)` pair on `len(s) = 10^5` with `k = 50000` inspects billions of substrings.
  - *Recomputing `max(counts.values())` on every shrink:* Still `O(26 * n) = O(n)` for uppercase letters, but unnecessary — and it would degrade to `O(n * |Σ|)` for a general alphabet.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** A window of length `L` is valid iff `L - true_max_freq <= k`, i.e., `L <= true_max_freq + k`. Suppose we have already seen a valid window of length `best = M + k` (where `M` was a peak single-character frequency). To beat `best`, we *must* find a future window whose true majority count is **strictly greater than `M`**. Therefore, keeping `max_freq` at its historical maximum `M` (never decreasing it when `left` moves) is completely safe:
  - While `true_max_freq <= M`, `max_freq` stays `M`, so the window width is capped at `M + k` — it can never falsely grow past `best`!
  - The moment a genuinely higher frequency `M' > M` appears inside the window, `counts[char]` exceeds `M`, updating `max_freq` to `M'` and allowing the window to grow to `M' + k` — which is guaranteed to be a *real* valid window because `counts` always holds exact frequencies for `[left, right]`.
- **State / Invariant:**
  - `counts` holds the **exact** frequency of every letter inside `[left, right]`.
  - `max_freq = max` of `counts[c]` over all states encountered up to `right`.
  - Every time the window expands beyond `max_freq + k`, `left` advances by `1`, so `right - left + 1` is non-decreasing and equals the length of the longest valid window seen so far.
- **Transition / Progression:** For each `right`, add `s[right]` to `counts`, update `max_freq`, and if `(right - left + 1) - max_freq > k`, decrement `counts[s[left]]` and increment `left` by `1`. Update `best = max(best, right - left + 1)`.

---

## 6. Visual Dry Run
Input: `s = "AABABBA", k = 1` (Example 2 — highlights the stale `max_freq` invariant)

```text
right | ch | counts (after add) | max_freq | L - max_freq > 1? | Action           | Window [L..R] | best
------+----+--------------------+----------+-------------------+------------------+---------------+-----
  0   | A  | {A:1}              |    1     | 1 - 1 = 0 (No)    | keep             | [0..0] "A"    |  1
  1   | A  | {A:2}              |    2     | 2 - 2 = 0 (No)    | keep             | [0..1] "AA"   |  2
  2   | B  | {A:2, B:1}         |    2     | 3 - 2 = 1 (No)    | keep             | [0..2] "AAB"  |  3
  3   | A  | {A:3, B:1}         |    3     | 4 - 3 = 1 (No)    | keep             | [0..3] "AABA" |  4
  4   | B  | {A:3, B:2}         |    3     | 5 - 3 = 2 (Yes)   | drop s[0]=A, L=1 | [1..4] "ABAB"*|  4
  5   | B  | {A:2, B:3}         |    3     | 5 - 3 = 2 (Yes)   | drop s[1]=A, L=2 | [2..5] "BABB" |  4
  6   | A  | {A:2, B:3}         |    3     | 5 - 3 = 2 (Yes)   | drop s[2]=B, L=3 | [3..6] "ABBA" |  4
```

*Key decision at `right = 4`:* After dropping `s[0] = 'A'`, the window `[1..4] = "ABAB"` has `counts = {A:2, B:2}`, so its *true* max frequency is `2`, while `max_freq` stays stale at `3`. Even though `"ABAB"` is invalid for `k = 1`, its length is only `4` (not larger than `best = 4`), and the window cannot reach length `5` unless some letter's exact count inside `counts` hits `4`.

Final output: `4`.

---

## 7. Implementation Blueprint
1. **Initialize:** Create an empty frequency map `counts = {}` and set `left = 0`, `max_freq = 0`, `best = 0`.
2. **Main loop:** Iterate `right, char` over `enumerate(s)`.
3. **Update / Transition:**
   - Increment `counts[char]` by `1`.
   - Update `max_freq = max(max_freq, counts[char])`.
   - If `(right - left + 1) - max_freq > k`:
     - Decrement `counts[s[left]]` by `1`.
     - Increment `left` by `1`.
   - Update `best = max(best, right - left + 1)`.
4. **Finalize:** Return `best` (note: since the window never shrinks, `len(s) - left` equals `best` at the end too).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `k = 0`: No replacements allowed; the algorithm naturally finds the longest run of identical characters (`L - max_freq <= 0` means all characters in the window match).
  - `k >= len(s) - 1`: Every character except one can be replaced, so the entire string is valid and the answer is `len(s)`.
  - `len(s) = 1`: Returns `1` for any `k >= 0`.
  - All distinct characters (e.g., `"ABCDEF", k = 2`): `max_freq` stays `1`, so the window grows to `1 + 2 = 3` and slides at width `3`.
- **Implementation traps:**
  - **Forgetting to decrement `counts[s[left]]` when sliding `left`:** Even though `max_freq` is allowed to stay stale, `counts` *must* remain exact for `[left, right]` — otherwise an exited letter's count could falsely inflate `max_freq` later and grow the window past the true answer.
  - **Updating `best` before the `if` slide check:** If you record `right - left + 1` before sliding `left` on an invalid window, you will overcount by `1`.
  - **Assuming the final window `[left, len(s) - 1]` is itself a valid substring:** Only its *length* is guaranteed equal to `best`; the final window slice itself may be invalid (as in `"ABBA"` at `right = 6` in the dry run). If a follow-up asks for the *actual substring*, capture `(left, right)` only when `right - left + 1` strictly increases.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `340. Longest Substring with At Most K Distinct Characters` | Not in repo | Variable-size sliding window with a frequency map, but constrains the number of *distinct* keys (`len(counts) <= k`) rather than non-majority replacements (`L - max_freq <= k`). |
| `3. Longest Substring Without Repeating Characters` | `run 3` | Variable-size sliding window maximizing length with zero allowed duplicates (`counts[c] <= 1`) and no replacement budget. |
| `1438. Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit` | Not in repo | Can also use the non-shrinking `if`-slide trick when maximizing window length, replacing the frequency map with min/max monotonic deques. |
| `76. Minimum Window Substring` | `run 76` | Contrasts a *minimum*-length covering window (which must shrink aggressively with `while`) against this problem's *maximum*-length non-shrinking window. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. For a window of length `L`, what is the minimum number of replacements needed to make every character identical, and why?
2. Why is it safe to leave `max_freq` stale (never decrementing it when `left` advances), yet **not** safe to leave `counts` stale?
3. If an interviewer asks you to also return the actual optimal substring (not just its length), why can't you just return `s[left:]` at the end of the loop?

</details>
