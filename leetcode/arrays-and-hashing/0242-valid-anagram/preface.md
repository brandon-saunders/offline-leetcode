# Preface: 242. Valid Anagram

> **Topic:** `arrays-and-hashing` · **Difficulty:** Easy · **Core Pattern:** Character Frequency Hash Map (Counting)

---

## 1. Prerequisites & Core Concepts

### Character Frequency Hash Map (Multiset Equivalence)
- **What it is:** A mapping from each character to its occurrence count (`char → count`). Two strings are anagrams if and only if they represent the exact same *multiset* of characters — identical characters with identical multiplicities, regardless of order.
- **How it works:** First verify that `s` and `t` have the same length. Then tally every character in `s` as an "available supply", and walk through `t` decrementing each character's supply by `1`. If any character in `t` tries to spend from an empty count (`0`), the strings cannot be anagrams.
- **Key operations & costs:**
  - Length check `len(s) != len(t)`: O(1) time
  - Hash map lookup / increment / decrement: O(1) average time per character
  - Total across both strings of length `n`: O(n) time, O(k) space (where `k` is the number of distinct characters; `k <= 26` → O(1) for lowercase English letters)
- **Python toolkit:**
```python
from collections import Counter
```
  - Plain `dict` (used directly in `solution.md`): `counts.get(char, 0)` safely reads `0` for unseen keys without raising `KeyError`, making both incrementing (`counts[c] = counts.get(c, 0) + 1`) and early-exit checking (`if counts.get(c, 0) == 0: return False`) clean and explicit.
  - `Counter(s) == Counter(t)` is Python's concise stdlib equivalent (builds two frequency maps in O(n) and compares them), though the single-map count-up / count-down pattern avoids allocating a second map and exits early on the first mismatch.

---

## 2. Problem Reframing
- **In plain English:** Check whether string `t` can be formed by rearranging all characters of string `s` using every character the exact same number of times.
- **Input → Output:** Given two lowercase strings `s` and `t` (`1 <= len(s), len(t) <= 5 × 10^4`), return `True` if `t` is an anagram of `s`, and `False` otherwise.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "same characters with exactly the same number of occurrences, possibly in a different order" | Order-invariant multiset equality → character frequency counting. |
| `1 <= len(s), len(t) <= 5 * 10^4` | Linear O(n) counting beats O(n log n) sorting and avoids O(n²) repeated deletions. |
| "only lowercase English letters" | Alphabet size `k <= 26`, bounding frequency-map space to O(1). |
| Follow-up: "if inputs could contain Unicode characters?" | A hash map (`dict`) handles arbitrary Unicode code points automatically in O(k) space, unlike a fixed 26-element array. |

**What this rules out:**
- **Set equality (`set(s) == set(t)`):** Discards multiplicities, so `"aab"` and `"abb"` falsely compare equal.
- **Sorting (`sorted(s) == sorted(t)`):** Valid O(n log n) baseline, but pays unnecessary sorting cost and O(n) space when only character counts matter.

---

## 4. The Trap: Why the Obvious Approach Fails
- **Trap 1 (Checking distinct characters only):** Testing `len(s) == len(t) and set(s) == set(t)` ignores counts.
  - **Counterexample:** `s = "aab"`, `t = "abb"`. Both have length `3` and set `{'a', 'b'}`, yet `'a'` appears twice in `s` and only once in `t` → must return `False`.
- **Trap 2 (Forgetting the upfront length guard):** When using a single-map count-up / count-down loop, skipping `if len(s) != len(t): return False` silently breaks when `t` is a proper sub-multiset of `s`.
  - **Counterexample:** `s = "ab"`, `t = "a"`. Pass 1 builds `{'a': 1, 'b': 1}`. Pass 2 decrements `'a'` to `0` and finishes without ever seeing a `0` count — falsely returning `True` even though `'b'` was left over!
- **Trap 3 (Sorting or repeated string deletion):** `sorted(s) == sorted(t)` does O(n log n) work instead of O(n), while repeatedly removing matched characters from a copy of `t` degrades to O(n²).

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Once `len(s) == len(t)` is guaranteed, `t` is an anagram of `s` if and only if every character in `t` can decrement `s`'s frequency budget without ever trying to decrement a `0`. You do **not** need a third pass to check that all counts end at `0`! Why? The total sum of counts starts at `len(s)`, each of the `len(t) == len(s)` steps subtracts `1`, and no count ever goes negative — so by conservation of sum, every single count must be exactly `0` at the end.
- **State / Invariant:**
  - After scanning `s`: `counts[c]` equals the exact number of occurrences of character `c` in `s`, and $\sum_c \text{counts}[c] = \text{len}(s)$.
  - During the scan of `t`: `counts[c]` equals the remaining unmatched occurrences of `c` from `s`, always staying `>= 0`.
- **Transition / Progression:** Pass 1 increments `counts[c]` for each `c` in `s`. Pass 2 checks `counts.get(c, 0) == 0` for each `c` in `t` (returning `False` immediately on any deficit) and otherwise decrements `counts[c]` by `1`.

---

## 6. Visual Dry Run
Trace on Example 1: `s = "anagram"`, `t = "nagaram"` (`len(s) == len(t) == 7`):

```text
Pass 1 (count s = "anagram"):
  counts = {'a': 3, 'n': 1, 'g': 1, 'r': 1, 'm': 1}

Pass 2 (consume t = "nagaram"):
Step | char | counts.get(char, 0) | Action        | Remaining non-zero counts
-----+------+---------------------+---------------+----------------------------------
  1  | 'n'  | 1 (> 0)             | counts['n']-- | {a:3, g:1, r:1, m:1}
  2  | 'a'  | 3 (> 0)             | counts['a']-- | {a:2, g:1, r:1, m:1}
  3  | 'g'  | 1 (> 0)             | counts['g']-- | {a:2, r:1, m:1}
  4  | 'a'  | 2 (> 0)             | counts['a']-- | {a:1, r:1, m:1}
  5  | 'r'  | 1 (> 0)             | counts['r']-- | {a:1, m:1}
  6  | 'a'  | 1 (> 0)             | counts['a']-- | {m:1}
  7  | 'm'  | 1 (> 0)             | counts['m']-- | {}

All characters consumed without underflow -> return True
```

Contrast with Example 2: `s = "rat"`, `t = "car"` (`len == 3`):
- Pass 1: `counts = {'r': 1, 'a': 1, 't': 1}`.
- Pass 2, step 1 (`char = 'c'`): `counts.get('c', 0) == 0` → immediately returns `False`!

---

## 7. Implementation Blueprint
1. **Guard lengths:** If `len(s) != len(t)`, return `False` immediately.
2. **Build supply map:** Initialize an empty dictionary `counts`. Loop through every character in `s` and increment its count using `.get(char, 0) + 1`.
3. **Consume with `t`:** Loop through every character in `t`. If `counts.get(char, 0) == 0`, return `False` immediately; otherwise decrement `counts[char]` by `1`.
4. **Finalize:** If the loop completes without hitting zero, return `True`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Different lengths (`s = "a"`, `t = "ab"` or `s = "ab"`, `t = "a"`): Caught instantly by the upfront length check.
  - Length 1 (`s = "a", t = "a"` → `True`; `s = "a", t = "b"` → `False`).
  - Identical strings (`s == t`): Always `True` (anagrams include the identity permutation).
  - Unicode follow-up: Using a `dict` works unchanged for arbitrary Unicode characters (O(k) space for `k` distinct characters); a fixed 26-slot array using `ord(c) - ord('a')` would crash with `IndexError` on non-ASCII characters.
- **Implementation traps:**
  - **Omitting `len(s) != len(t)`:** Causes false positives whenever `t` is shorter than `s` and every character of `t` is available in `s`.
  - **Direct indexing `counts[char]` without `.get()`:** Raises `KeyError` on the first character in `t` that never appeared in `s`.
  - **Decrementing before checking:** Checking `< 0` *after* decrementing works only if you guard missing keys first; checking `counts.get(char, 0) == 0` *before* decrementing avoids both `KeyError` and negative values.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `49. Group Anagrams` | `run 49` | Groups many strings into anagram buckets using a canonical frequency signature (26-count tuple) as the hash-map key. |
| `438. Find All Anagrams in a String` | Not in repo | Extends anagram checking to every fixed-length window inside a longer text by maintaining a sliding frequency map. |
| `567. Permutation in String` | `run 567` | Asks whether *any* substring of `s2` is an anagram of `s1` using the same sliding character-count technique. |
| `1657. Determine if Two Strings Are Close` | Not in repo | Relaxes anagram equivalence to matching character sets plus matching *sorted frequency multisets*. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Once `len(s) == len(t)` is checked, why don't we need a third pass to verify every value in `counts` reached `0`?
2. Give a concrete counterexample where omitting the `len(s) != len(t)` check makes the count-up / count-down algorithm return the wrong answer.
3. How does the hash-map solution handle the Unicode follow-up compared to a 26-element array?

</details>
