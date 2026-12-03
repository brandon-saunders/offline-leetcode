# Preface: 115. Distinct Subsequences

> **Topic:** `2d-dp` · **Difficulty:** Hard · **Core Pattern:** Two-String Counting DP (0/1 Knapsack-Style Reverse 1D Scan)

---

## 1. Prerequisites & Core Concepts
### Two-String Subsequence Counting DP
- **What it is:** A prefix-matching DP where `dp[i][j]` counts how many distinct ways we can choose indices from `s[:i]` to spell `t[:j]`.
- **How it works:** For each source character `s[i - 1]` and target prefix `t[:j]`, we face a binary choice:
  1. **Skip `s[i - 1]`:** Every way to form `t[:j]` from `s[:i - 1]` remains valid (`dp[i - 1][j]`).
  2. **Use `s[i - 1]` (only when `s[i - 1] == t[j - 1]`):** Every way to form `t[:j - 1]` from `s[:i - 1]` can be extended by appending `s[i - 1]` (`dp[i - 1][j - 1]`).
  Because these two sets of index choices are disjoint (one excludes index `i - 1`, the other includes it), their counts simply add.
- **Key operations & costs:**
  - Full 2D DP: `O(m · n)` time, `O(m · n)` space (`m = len(s)`, `n = len(t)`).
  - Space-optimized 1D DP: `O(m · n)` time, `O(n)` space by collapsing the table to a single array updated right to left.
- **Python toolkit:** No standard-library imports are required — only Python built-ins are needed:
  - `list` initialization (`[0] * (len(t) + 1)`) stores prefix counts in `O(n)` space.
  - Reverse `range(len(t), 0, -1)` scans target lengths from `n` down to `1`, matching the 0/1-knapsack in-place update pattern.
  - Python's arbitrary-precision `int` avoids intermediate overflow concerns (the final answer fits in a signed 32-bit integer).

---

## 2. Problem Reframing
- **In plain English:** Given a source string `s` and a target string `t`, count how many different subsets of positions in `s` read out `t` from left to right. Two subsequences that spell `t` using different indices of `s` count as distinct.
- **Input → Output:** Two strings `s` and `t` of uppercase/lowercase English letters (case-sensitive) → a non-negative integer count of valid subsequences (`0` if `t` cannot be formed, including whenever `len(t) > len(s)`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Count the subsequences of `s` ... spell `t`" + "different choices of kept positions count separately" | Exact counting DP over prefixes `(i, j)` with additive transitions (skip vs. match), not a greedy or boolean check. |
| `1 <= len(s), len(t) <= 1000` | `m · n <= 10^6` states — `O(m · n)` DP fits comfortably in time, while `O(2^m)` backtracking is impossible. |
| Each character of `s` can be used **at most once** to extend a prefix of `t` | Identical dependency structure to 0/1 Knapsack: row `i` reads only `(i - 1, j)` and `(i - 1, j - 1)`, enabling a reverse 1D scan. |
| Case-sensitive matching across two strings | Direct character equality `s[i - 1] == t[j - 1]` with no normalization. |

**What this rules out:**
- **Multiplying per-character frequencies:** Fails completely because subsequence characters must appear *in order* (e.g., `s = "ba"`, `t = "ab"` has matching frequencies but `0` valid subsequences).
- **Greedy left-to-right matching:** Finds at most one subsequence, whereas we need the exact total across all branching choices.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Write recursive DFS `dfs(i, j)` that branches on skipping `s[i]` and (if equal) matching `s[i]` with `t[j]`. Or, once optimizing to 1D DP, update `counts[length]` in a forward loop `for length in range(1, len(t) + 1)`.
- **Counterexample / Bottleneck:**
  - *Unmemoized DFS blows up on:* `s = "a" * 50`, `t = "a" * 25`. The recursion tree explores `C(50, 25) ≈ 1.26 × 10^14` paths (`O(2^m)`), repeatedly recomputing the same `(i, j)` pairs.
  - *Forward 1D loop fails on:* `s = "ab"`, `t = "bb"` (true answer: `0`).
    - Start: `counts = [1, 0, 0]`. After `'a'`: `[1, 0, 0]`.
    - On `char = 'b'` with a **forward** loop:
      - `length = 1`: `'b' == t[0]` → `counts[1] += counts[0]` → `[1, 1, 0]`.
      - `length = 2`: `'b' == t[1]` → `counts[2] += counts[1]` → `[1, 1, 1]` (**wrong!**).
    - The single `'b'` in `s` was reused twice in the same iteration to match both `'b'`s in `t`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Think of each target prefix `t[:j]` as a bucket holding the number of ways we have built it so far using the processed prefix of `s`. Every time a new character `char` arrives from `s`, it can *never* destroy existing subsequences — it only creates **new** ways to finish any prefix `t[:length]` whose last character equals `char`, by appending `char` to every existing way of forming `t[:length - 1]`.
- **State / Invariant:**
  - 2D form: `dp[i][j]` = number of distinct subsequences of `s[:i]` equal to `t[:j]`.
  - Base case: `dp[i][0] = 1` for all `i` (there is always exactly `1` way to form the empty string `""`: delete everything), and `dp[0][j] = 0` for `j >= 1`.
  - 1D form: Before processing `s[i - 1]`, `counts[j]` equals `dp[i - 1][j]`.
- **Transition / Progression:**
  - `dp[i][j] = dp[i - 1][j] + (dp[i - 1][j - 1] if s[i - 1] == t[j - 1] else 0)`.
  - In 1D, `counts[length]` already holds `dp[i - 1][length]` (the "skip" term!), so we only add `counts[length - 1]` when `char == t[length - 1]`.
  - Iterating `length` **backward** (`len(t)` down to `1`) guarantees `counts[length - 1]` has not been modified for the current `char` yet, so each character of `s` contributes at most once per subsequence.

---

## 6. Visual Dry Run
Tracing **Example 1**: `s = "rabbbit"`, `t = "rabbit"` (`len(t) = 6`), using 1D `counts` updated **right to left** (`length = 6` down to `1`):

```text
Target index (length):   0("")  1(r)  2(a)  3(b)  4(b)  5(i)  6(t)
-------------------------------------------------------------------
Initial                  1      0     0     0     0     0     0
char = 'r'               1      1     0     0     0     0     0   <- len 1 += counts[0]
char = 'a'               1      1     1     0     0     0     0   <- len 2 += counts[1]
char = 'b' (1st b)       1      1     1     1     0     0     0   <- len 4: +0; then len 3: +1
char = 'b' (2nd b)       1      1     1     2     1     0     0   <- len 4: 0+1=1; then len 3: 1+1=2
char = 'b' (3rd b)       1      1     1     3     3     0     0   <- len 4: 1+2=3; then len 3: 2+1=3
char = 'i'               1      1     1     3     3     3     0   <- len 5 += counts[4]
char = 't'               1      1     1     3     3     3     3   <- len 6 += counts[5]
```

Look closely at **2nd `'b'`**: because we update `length = 4` *before* `length = 3`, `counts[4]` reads the old `counts[3] = 1` (using 1st `'b'` + 2nd `'b'`), and only then does `counts[3]` increase from `1` to `2`. On the **3rd `'b'`**, `counts[4]` becomes `1 + 2 = 3` (all `C(3, 2) = 3` pairs of `'b'`s). Final answer: `counts[6] = 3`.

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Guard early: if `len(t) > len(s)`, return `0`.
   - Create a 1D integer array `counts` of length `len(t) + 1`, filled with `0`, and set `counts[0] = 1` (one way to match the empty prefix).
2. **Main loop:**
   - Iterate `char` through every character of `s` from left to right.
   - Inside, iterate `length` downward from `len(t)` down to `1` inclusive.
3. **Update / Transition:**
   - If `char == t[length - 1]`, add `counts[length - 1]` into `counts[length]`.
   - If they do not match, leave `counts[length]` unchanged (automatically carrying forward the "skip `char`" count).
4. **Finalize:**
   - After scanning all of `s`, return `counts[-1]`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `len(t) > len(s)` → impossible to form a longer subsequence from a shorter string; early-return `0`.
  - `s == t` → every character matches in sequence, returning `1`.
  - No matching characters at all → `counts[1:]` stays all `0`, returning `0`.
  - Single-character strings (`len(s) == len(t) == 1`) → returns `1` if equal, `0` otherwise.
- **Implementation traps:**
  - **Forward inner loop in 1D DP:** Updating `length` from `1` to `len(t)` corrupts `counts[length - 1]` before `counts[length]` reads it, causing repeated letters in `t` (like `"bb"` in `"rabbit"`) to overcount.
  - **Forgetting `counts[0] = 1`:** If `counts[0]` is `0`, no first character of `t` can ever accumulate a positive count and the result is always `0`.
  - **Wrong indexing into `t`:** `length` is a 1-based prefix length (`1..len(t)`), so its last character is `t[length - 1]`, not `t[length]`.
  - **Case sensitivity:** `'A'` and `'a'` are distinct; do not call `.lower()`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `1143. Longest Common Subsequence` | `run 1143` | Same two-string `(i, j)` prefix structure, but takes `max` over match length instead of summing subsequence counts. |
| `72. Edit Distance` | `run 72` | Two-string prefix DP with `(i - 1, j)` and `(i - 1, j - 1)` dependencies, minimizing edit operations instead of counting deletions. |
| `97. Interleaving String` | `run 97` | Two-string prefix DP with 1D compression, but scans left to right because it reads `(i, j - 1)` from the current row. |
| `416. Partition Equal Subset Sum` | `run 416` | Uses the exact same reverse-order 1D DP loop so each input item is used at most once. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is `dp[i][0] = 1` for every `i`, while `dp[0][j] = 0` for every `j >= 1`?
2. Why does the 1D space-optimized loop iterate `length` from `len(t)` down to `1` instead of `1` to `len(t)`? Give a tiny input where forward iteration fails.
3. In the 1D loop, where did the "skip `s[i - 1]`" term (`dp[i - 1][j]`) go?

</details>
