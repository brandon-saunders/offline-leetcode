# Preface: 139. Word Break

> **Topic:** `1d-dp` · **Difficulty:** Medium · **Core Pattern:** 1D Prefix Reachability DP + Hash Set

---

## 1. Prerequisites & Core Concepts

### 1D Prefix Reachability DP
- **What it is:** A bottom-up boolean dynamic programming pattern where `reachable[end]` records whether the prefix `s[:end]` can be validly decomposed into consecutive dictionary words.
- **How it works:** Rather than exploring every branching segmentation of `s` from scratch, you solve prefixes from length `1` up to `len(s)`. A prefix `s[:end]` is segmentable if and only if there is some word length `size <= end` such that the earlier prefix `s[:end - size]` is already reachable **and** the trailing slice `s[end - size:end]` exists in the dictionary.
- **Key operations & costs:**
  - Let `n = len(s)`, `W` = total characters in `wordDict`, and `L` = maximum word length (`<= 20`).
  - Building the dictionary hash set and sorted distinct lengths: `O(W + L log L)`.
  - DP transitions: `n` endpoints × at most `L` distinct word lengths × `O(L)` substring slice and hash lookup = `O(W + n · L²)` time.
  - Auxiliary space: `O(n + W)` for the DP array and word set.

### Hash Set Lookup & Length Pruning
- **What it is:** Storing `wordDict` in a hash set for `O(1)` average membership queries (in string length `O(L)`), paired with a sorted list of the distinct word lengths actually present in `wordDict`.
- **How it works:** Instead of checking every split index `start` from `0` to `end - 1` (up to `300` checks), you only test `size` values that exist in `wordDict` (at most `20` distinct lengths), breaking as soon as `size > end` or a match is found.
- **Python toolkit:** No standard-library imports are needed — Python built-ins cover every step:
  - `words = set(wordDict)` converts the word list into an `O(1)`-lookup hash set (searching a `list` directly is `O(len(wordDict))` per check).
  - `lengths = sorted({len(word) for word in words})` builds the deduplicated, ascending list of valid word lengths so you can `break` early once `size > end`.
  - Short-circuit `and`: write `if reachable[end - size] and s[end - size:end] in words:` so Python skips creating and hashing the substring slice whenever `reachable[end - size]` is `False`.

---

## 2. Problem Reframing
- **In plain English:** Determine whether `s` can be chopped completely into consecutive pieces such that every piece appears in `wordDict` (words may be reused any number of times, and unused dictionary words are fine).
- **Input → Output:** Given a lowercase string `s` and a list of distinct lowercase strings `wordDict`, return `True` if at least one full segmentation exists, or `False` otherwise.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Decide whether the entire string `s` can be divided into ... consecutive words" | Feasibility (boolean) over contiguous prefix partitions — classic 1D prefix DP. |
| "Dictionary words may be used more than once" | Transitions are stateless with respect to which words were already used; only the current string index matters. |
| `1 <= len(s) <= 300`, `1 <= len(wordDict) <= 1000`, `1 <= len(wordDict[i]) <= 20` | `L <= 20` is tiny! Looping over distinct word lengths gives at most `300 × 20 = 6,000` checks (even faster than checking all `n² = 90,000` split pairs or all `1,000` dictionary words per index). |

**What this rules out:**
- **Greedy longest-match or shortest-match segmentation:** Committing to the first or longest matching prefix can trap you in a dead end even when an alternative split succeeds.
- **Pure DFS without memoization:** Overlapping suffixes explode exponentially when multiple dictionary words share prefixes.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (1 — Greedy matching):** Repeatedly peel off the longest (or shortest) dictionary word matching the front of `s`.
  - **Counterexample:** Let `s = "cars"` and `wordDict = ["car", "ca", "rs"]`. Longest-match greedily takes `"car"`, leaving `"s"` (which is not in `wordDict`) and wrongly returns `False`. The valid split is `"ca" + "rs"`.
- **First instinct (2 — Plain backtracking DFS):** Try every prefix match `s[start:end]` and recurse on `dfs(end)`.
  - **Bottleneck:** Without caching visited `start` indices, `s = "a" * 30 + "b"` with `wordDict = ["a", "aa", "aaa", "aaaa"]` re-evaluates the doomed suffix ending in `"b"` exponentially many times (`O(2^n)`), causing TLE.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Whether the remainder `s[end:]` can be segmented does not depend on *how* you segmented `s[:end]` — only on *whether* `s[:end]` is segmentable at all. Collapsing all paths that land on index `end` into a single boolean `reachable[end]` eliminates exponential re-exploration.
- **State / Invariant:**
  - `reachable[end]` = `True` if and only if the prefix `s[:end]` can be formed by concatenating zero or more words from `wordDict`.
  - Base case: `reachable[0] = True` (the empty prefix requires zero words and anchors the first word's match).
- **Transition / Progression:**
  - Process `end` left to right from `1` to `len(s)`.
  - For each distinct `size` in sorted `lengths`:
    - If `size > end`, stop checking further lengths (all remaining lengths are even larger).
    - If `reachable[end - size]` is `True` and `s[end - size:end]` is in `words`, set `reachable[end] = True` and `break` (one valid way is enough).

---

## 6. Visual Dry Run
Tracing Example 3: `s = "catsandog"`, `wordDict = ["cats", "dog", "sand", "and", "cat"]`.
`words = {"cats", "dog", "sand", "and", "cat"}`, `lengths = [3, 4]`.

```text
Index:     0   1   2   3   4   5   6   7   8   9
Char:          c   a   t   s   a   n   d   o   g
Init:      T   F   F   F   F   F   F   F   F   F

end | prefix      | checks (size in [3, 4])                                  | reachable[end]
----+-------------+----------------------------------------------------------+---------------
 1  | "c"         | size=3 > 1 -> break                                      | False
 2  | "ca"        | size=3 > 2 -> break                                      | False
 3  | "cat"       | size=3: reachable[0]=T & "cat" in words  -> MATCH, break | True
 4  | "cats"      | size=3: reachable[1]=F; size=4: reachable[0]=T & "cats"  | True
 5  | "catsa"     | size=3: reachable[2]=F; size=4: reachable[1]=F           | False
 6  | "catsan"    | size=3: reachable[3]=T & "san" not in words; size=4: F   | False
 7  | "catsand"   | size=3: reachable[4]=T & "and" in words  -> MATCH, break | True
 8  | "catsando"  | size=3: reachable[5]=F; size=4: reachable[4]=T & "ando"  | False
 9  | "catsandog" | size=3: reachable[6]=F (skips "dog"!); size=4: [5]=F     | False

Final array: [T, F, F, T, T, F, F, T, F, F] -> return reachable[9] = False
```

Key decision at `end = 9`: even though `"dog"` is in `words`, checking `reachable[9 - 3] = reachable[6]` is `False` (prefix `"catsan"` is unreachable), so `"dog"` cannot complete a valid segmentation.

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Convert `wordDict` into a hash set `words`.
   - Extract the distinct word lengths into a sorted list `lengths`.
   - Create boolean array `reachable` of length `len(s) + 1` initialized to `False`, with `reachable[0] = True`.
2. **Outer loop:** Iterate `end` from `1` through `len(s)` inclusive.
3. **Inner loop & transition:** For each `size` in `lengths`:
   - If `size > end`, `break` early.
   - If `reachable[end - size]` is `True` and `s[end - size:end]` is in `words`, set `reachable[end] = True` and `break`.
4. **Finalize:** Return `reachable[-1]` (i.e. `reachable[len(s)]`).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single-character string (`s = "a"`, `wordDict = ["a"]` or `["b"]`): checks `end = 1, size = 1` cleanly.
  - All dictionary words longer than `s` (e.g. `s = "hi"`, `wordDict = ["hello"]`): `size > end` breaks on every step and returns `False`.
  - Repeated word reuse (`s = "applepenapple"`, `wordDict = ["apple", "pen"]`): naturally supported because `words` is never depleted.
- **Implementation traps:**
  - **Array length off-by-one:** `reachable` must have size `len(s) + 1`, not `len(s)`, so index `0` represents the empty prefix and index `len(s)` represents the full string.
  - **Forgetting `set(wordDict)`:** Checking `s[end - size:end] in wordDict` on a list turns every lookup into `O(len(wordDict) · L)` instead of `O(L)`.
  - **Checking the slice before `reachable[end - size]`:** Always test `reachable[end - size]` first so Python's short-circuit `and` avoids slicing and hashing unreachable substrings.
  - **Forgetting `break` after `reachable[end] = True`:** Not wrong, just wasted work checking larger lengths once `end` is already confirmed reachable.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `91. Decode Ways` | `run 91` | Same 1D prefix-segmentation DP, but with fixed token lengths `{1, 2}` and counting total ways instead of boolean reachability. |
| `322. Coin Change` | `run 322` | Same unbounded-reuse 1D DP looking back by candidate sizes (`dp[end - size]`), optimizing minimum count instead of a boolean. |
| `208. Implement Trie (Prefix Tree)` | `run 208` | Offers an alternative dictionary representation that matches characters forward from reachable indices without slicing substrings. |
| `131. Palindrome Partitioning` | `run 131` | Also partitions a string into valid contiguous pieces, but enumerates all valid partitions via backtracking rather than deciding feasibility. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Give a concrete counterexample showing why greedily matching the longest dictionary word from left to right can return `False` when a valid segmentation exists.
2. Why does iterating over `lengths = sorted({len(w) for w in words})` beat iterating over all `0 <= start < end` or over all `word in wordDict` under these constraints?
3. Why is `reachable[0] = True` necessary, and why should `reachable[end - size]` be checked before `s[end - size:end] in words`?

</details>
