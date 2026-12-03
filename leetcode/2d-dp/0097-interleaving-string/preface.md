# Preface: 97. Interleaving String

> **Topic:** `2d-dp` · **Difficulty:** Medium · **Core Pattern:** Two-String Prefix DP (Grid Reachability + 1D Rolling Array)

---

## 1. Prerequisites & Core Concepts
### Two-String Prefix Dynamic Programming
- **What it is:** A grid-based DP where cell `(i, j)` summarizes everything we need to know about matching the first `i` characters of `s1` (`s1[:i]`) and the first `j` characters of `s2` (`s2[:j]`).
- **How it works:** Imagine an `(m + 1) × (n + 1)` grid where moving **down** from `(i - 1, j)` to `(i, j)` consumes `s1[i - 1]` and moving **right** from `(i, j - 1)` to `(i, j)` consumes `s2[j - 1]`. Because every step consumes exactly one source character, any path reaching `(i, j)` has already matched `i + j` characters of `s3`. Solving the problem reduces to checking whether a valid monotone path exists from `(0, 0)` to `(m, n)`.
- **Key operations & costs:**
  - Table dimensions: `(m + 1) × (n + 1)` where `m = len(s1)` and `n = len(s2)`.
  - Per-state transition: `O(1)` (two boolean checks against `s3[i + j - 1]`).
  - Full 2D DP: `O(m · n)` time, `O(m · n)` space.
  - Rolling 1D DP: `O(m · n)` time, `O(n)` space (answering the follow-up).
- **Python toolkit:** No standard-library imports are required — only Python built-ins are needed:
  - `list` multiplication (`[False] * (n + 1)`) creates a flat 1D boolean row safely (avoid `[[False] * (n + 1)] * (m + 1)` in 2D, which aliases rows).
  - Boolean short-circuit operators (`and`, `or`) cleanly express the two-source reachability rule.
  - `len()` provides `O(1)` string lengths for the upfront guard and loop bounds.

---

## 2. Problem Reframing
- **In plain English:** Given two source strings `s1` and `s2` and a target string `s3`, decide whether `s3` can be assembled by merging `s1` and `s2` character by character while preserving the left-to-right order of each source. Notice that the "alternating pieces differing by at most one" phrasing is automatically satisfied by any valid order-preserving merge.
- **Input → Output:** Three lowercase strings `s1`, `s2`, `s3` → a boolean (`True` if a valid interleaving exists, `False` otherwise). Empty strings are allowed; if `len(s1) + len(s2) != len(s3)`, the answer is immediately `False`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Interleaving all characters of `s1` and `s2`, keeping each source string's internal order" | Two independent prefix pointers `(i, j)` determine the target index `k = i + j` automatically — classic two-string 2D DP. |
| `0 <= len(s1), len(s2) <= 100`, `0 <= len(s3) <= 200` | `m · n <= 10,000` states, so `O(m · n)` time runs effortlessly while `O(2^(m + n))` recursion times out. |
| "Can you use only `O(len(s2))` additional memory?" | Each row `i` depends only on row `i - 1` and the current row's left neighbor, signaling a 1D rolling-row optimization. |
| Repeated characters can match both `s1[i]` and `s2[j]` at the same `s3[k]` | Local tie-breaking is ambiguous; we must explore/merge overlapping `(i, j)` subproblems rather than committing greedily. |

**What this rules out:**
- **Greedy two pointers:** When `s1[i] == s2[j] == s3[i + j]`, picking one source arbitrarily can dead-end later.
- **Character-frequency counting alone (`Counter`):** Matching letter counts ignores internal character ordering (e.g., `s1 = "ab"`, `s2 = ""`, `s3 = "ba"`).

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Use two pointers `i` and `j` scanning `s3` left to right — whenever `s1[i] == s3[k]`, advance `i`; otherwise if `s2[j] == s3[k]`, advance `j`. Alternatively, run plain DFS branching on both sources whenever both match.
- **Counterexample / Bottleneck:**
  - *Greedy fails on:* `s1 = "aa"`, `s2 = "ab"`, `s3 = "aaba"`.
    - Greedy preferring `s1` consumes `s1[0] = 'a'` and `s1[1] = 'a'` for the first two `'a'`s of `s3`, leaving `s1` empty and `s2 = "ab"` to match `"ba"` → returns `False`.
    - Valid merge: `s1[0] ('a')`, `s2[0] ('a')`, `s2[1] ('b')`, `s1[1] ('a')` → `"aaba"` (`True`).
  - *Unmemoized DFS blows up on:* `s1 = "a" * 50`, `s2 = "a" * 50`, `s3 = "a" * 99 + "b"`. Every position branches 2 ways, exploring `O(2^(m + n))` paths to the same `(i, j)` pairs before returning `False`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** You do *not* need a 3D state `(i, j, k)`. Because every consumed character from `s1` or `s2` produces one character of `s3`, the target prefix length is strictly fixed as `k = i + j`. All paths that consume `i` characters of `s1` and `j` characters of `s2` are completely interchangeable going forward — only *whether* `(i, j)` is reachable matters.
- **State / Invariant:**
  - 2D form: `dp[i][j]` is `True` iff `s1[:i]` and `s2[:j]` can interleave to form `s3[:i + j]`.
  - 1D form: Before processing row `i`, `dp[j]` holds `dp[i - 1][j]` (from above). During row `i`, as `j` advances left to right, `dp[j - 1]` already holds `dp[i][j - 1]` (from the left) while `dp[j]` still holds `dp[i - 1][j]` (from above).
- **Transition / Progression:**
  - The final character of `s3[:i + j]` is `char = s3[i + j - 1]`. It had to come either from `s1[i - 1]` (requiring `dp[i - 1][j]` to be `True`) or from `s2[j - 1]` (requiring `dp[i][j - 1]` to be `True`).
  - In the 1D array, we **must** iterate `j` from `1` to `n` (left to right) so that `dp[j - 1]` reflects the *current* row `i` while `dp[j]` still reflects the *previous* row `i - 1`.

---

## 6. Visual Dry Run
Tracing **Example 1**: `s1 = "aabcc"`, `s2 = "dbbca"`, `s3 = "aadbbcbcac"`.
Each cell shows `T`/`F` for `dp[i][j]`, matching `s3[i + j - 1]`:

```text
          j=0   1(d)  2(b)  3(b)  4(c)  5(a)
i=0 ("")   T     F     F     F     F     F    <- row 0: s2[0]='d' != s3[0]='a'
i=1 (a)    T     F     F     F     F     F    <- s1[0]='a' matches s3[0]='a'
i=2 (a)    T     T     T     T     T     F    <- s1="aa" then s2="dbbc" matches s3[:6]="aadbbc"
i=3 (b)    F     T     T*    F     T     F    <- *at (3,2): both s1[2]='b' and s2[1]='b' match s3[4]='b'
i=4 (c)    F     F     T     T     T*    T    <- *at (4,4): both up & left reach s3[:8]="aadbbcbc"
i=5 (c)    F     F     F     T     F     T    <- (5,5): up dp[4][5]=T & s1[4]='c' == s3[9]='c' -> True
```

Key 1D rolling step at `i = 3` (`s1[2] = 'b'`):
- Start of row `i = 3`, `dp` holds row `2`: `[T, T, T, T, T, F]`.
- Update `dp[0]`: `dp[0] and ('b' == s3[2]='d')` → `F`.
- `j = 1` (`s3[3]='b'`): up `dp[1]=T & 'b'=='b'` (`T`) or left `dp[0]=F` → `T`.
- `j = 2` (`s3[4]='b'`): up `dp[2]=T & 'b'=='b'` (`T`) or left `dp[1]=T & 'b'=='b'` (`T`) → `T`.
- `j = 3` (`s3[5]='c'`): up `dp[3]=T & 'b'=='c'` (`F`) or left `dp[2]=T & 'b'=='c'` (`F`) → `F`.
- `j = 4` (`s3[6]='b'`): up `dp[4]=T & 'b'=='b'` (`T`) → `T`.
- `j = 5` (`s3[7]='c'`): up `dp[5]=F` and left `dp[4]=T & 'a'=='c'` (`F`) → `F`.
- End of row `i = 3`: `dp = [F, T, T, F, T, F]`. After row `i = 5`, `dp[-1]` is `True`.

---

## 7. Implementation Blueprint
1. **Initialize:**
   - First check if `len(s1) + len(s2) != len(s3)`; if so, return `False` immediately.
   - Allocate a 1D boolean list `dp` of length `len(s2) + 1`, all `False`, with `dp[0] = True`.
   - Pre-fill row `0` for `j` from `1` to `len(s2)`: `dp[j]` is `True` only if `dp[j - 1]` is `True` and `s2[j - 1] == s3[j - 1]`.
2. **Main loop:**
   - Iterate `i` from `1` to `len(s1)` (representing prefixes of `s1`).
   - First update column `0` (`dp[0]`): it stays `True` only if the previous `dp[0]` was `True` and `s1[i - 1] == s3[i - 1]`.
   - Then iterate `j` from `1` to `len(s2)` left to right.
3. **Update / Transition:**
   - Let `char = s3[i + j - 1]`.
   - Set `dp[j]` to `True` if `(old dp[j] is True and s1[i - 1] == char)` OR `(updated dp[j - 1] is True and s2[j - 1] == char)`; otherwise `False`.
4. **Finalize:**
   - After all rows complete, return `dp[-1]`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - All three strings empty (`"", "", ""`) → length check passes, `dp = [True]`, loops do not run, returns `True`.
  - One source empty (e.g., `s1 = "", s2 = "abc", s3 = "abc"`) → handled directly by row `0` (or column `0`) initialization.
  - Length mismatch (`len(s1) + len(s2) != len(s3)`) → must return `False` *before* indexing `s3[i + j - 1]` to avoid `IndexError` or false positives on a prefix of `s3`.
- **Implementation traps:**
  - **Forgetting to update `dp[0]` on each outer row `i`:** In the 1D version, `dp[0]` represents using *only* `s1[:i]` and none of `s2`. Leaving `dp[0] = True` forever falsely allows skipping mismatched prefixes of `s1`.
  - **Off-by-one indexing into `s1`, `s2`, `s3`:** State `(i, j)` uses 1-based prefix lengths, so the current characters are `s1[i - 1]`, `s2[j - 1]`, and `s3[i + j - 1]` (not `s3[i + j]`).
  - **Iterating `j` right to left in 1D:** That would read `dp[j - 1]` from the *previous* row `i - 1` instead of the current row `i`. Left-to-right is mandatory here.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `1143. Longest Common Subsequence` | `run 1143` | Same two-string `(i, j)` prefix DP table, but maximizes match length instead of checking boolean reachability. |
| `72. Edit Distance` | `run 72` | Two-string `(i, j)` DP with rolling-row compression, optimizing minimum edit cost across three transitions. |
| `115. Distinct Subsequences` | `run 115` | Two-string prefix DP that *counts* valid ways instead of checking feasibility, requiring right-to-left 1D updates. |
| `10. Regular Expression Matching` | `run 10` | Boolean two-string prefix DP with a similar reachability grid, extended with wildcard and Kleene-star transitions. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is a 2D state `(i, j)` sufficient instead of a 3D state `(i, j, k)` for `s1`, `s2`, and `s3`?
2. Give a short counterexample where greedy two-pointer matching fails, and explain why.
3. In the `O(len(s2))` 1D rolling array, why must `j` iterate left to right, and what must happen to `dp[0]` at the start of every row `i`?

</details>
