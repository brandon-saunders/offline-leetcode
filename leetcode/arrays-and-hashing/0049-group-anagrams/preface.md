# Preface: 49. Group Anagrams

> **Topic:** `arrays-and-hashing` · **Difficulty:** Medium · **Core Pattern:** Hash Map with Canonical Frequency Key (26-Element Count Tuple)

---

## 1. Prerequisites & Core Concepts
### Hash Map Grouping by Canonical Signature
- **What it is:** A partitioning technique where every input item is transformed into a deterministic, hashable *canonical key* such that two items belong to the same group if and only if they produce the exact same key.
- **How it works:** For lowercase English anagrams, two strings are anagrams iff they have identical counts for all 26 letters `'a'`–`'z'`. Building a 26-slot frequency array per word and converting it to an immutable `tuple` gives an `O(k)` signature (faster than sorting the string in `O(k log k)`).
- **Key operations & costs:**
  - Count characters in a word of length `k`: `O(k)`
  - Convert 26-element count list to tuple & hash it: `O(26) = O(1)`
  - Append word to bucket in `groups`: `O(1)` average
  - Overall for `n` strings of max length `k`: `O(n · k)` time, `O(n)` auxiliary key space (`O(n · k)` total including output)
- **Python toolkit:**
```python
from collections import defaultdict
```
  - `defaultdict(list)`: automatically initializes an empty list `[]` on the first access of any unseen key, letting you write `groups[key].append(word)` without `if key not in groups:` boilerplate.
  - `ord(char) - ord("a")`: maps `'a'`–`'z'` to array indices `0..25`.
  - `tuple(counts)`: Python `list` objects are mutable and unhashable (`TypeError` as dict keys), so convert `counts` to an immutable `tuple` before hashing.
  - `list(groups.values())`: extracts the grouped lists into the required `list[list[str]]` return type.

---

## 2. Problem Reframing
- **In plain English:** Partition a list of lowercase strings into buckets so that strings with the exact same multiset of characters land in the same bucket, preserving duplicate input strings. Neither bucket order nor intra-bucket order matters.
- **Input → Output:** `strs: list[str]` → `list[list[str]]`, where every occurrence from `strs` appears in exactly one inner anagram group.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Partition `strs` into groups of anagrams" | Equivalence-class grouping: map each item to a canonical signature and bucket via a hash map. |
| "Strings contain only lowercase English letters" | Fixed alphabet of size 26 unlocks a constant-size count tuple (`O(k)` per word) instead of `O(k log k)` sorting. |
| `1 <= len(strs) <= 10^4`, `0 <= len(strs[i]) <= 100` | `O(n^2 · k)` pairwise comparison (~10^10 ops) will TLE; `O(n · k)` (~10^6 ops) finishes easily. |
| "Every input occurrence must appear in exactly one group" | Duplicate strings (e.g., `["a", "a"]`) must both be kept — append to a `list`, never deduplicate with a `set`. |

**What this rules out:**
- **Pairwise comparison (`O(n^2)`):** Checking every pair of strings scales quadratically in `n` and times out at `n = 10^4`.
- **Sorting the outer list of strings:** Sorting `strs` alphabetically places `"ate"`, `"eat"`, and `"tea"` far apart instead of adjacent.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Compare each ungrouped string against all remaining strings (`O(n^2 · k log k)`), or try to invent a "shortcut" numeric hash like summing character codes (`sum(ord(c) for c in word)`) or XORing characters to avoid building a 26-tuple.
- **Counterexample / Bottleneck:**
  - **Character-sum collision:** `"ad"` (`97 + 100 = 197`) and `"bc"` (`98 + 99 = 197`) have the same length (`2`) and the same ASCII sum (`197`), yet they are **not** anagrams — a sum key falsely merges them into one group.
  - **XOR collision:** `"aa"` (`97 ^ 97 = 0`) and `"bb"` (`98 ^ 98 = 0`) both XOR to `0` and falsely merge.
  - **Sorting key vs. Count key:** `"".join(sorted(word))` is *correct* and concise (`O(n · k log k)`), and works for arbitrary Unicode alphabets, whereas the 26-count tuple eliminates the `log k` factor to achieve optimal `O(n · k)` time for lowercase English letters.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Anagram equivalence depends *only* on character multiplicities, never on character order. A 26-integer frequency vector `(c_a, c_b, ..., c_z)` is a **bijection** between anagram classes and count tuples: zero false collisions and zero missed matches.
- **State / Invariant:** After processing the first `i` strings in `strs`, `groups` maps every distinct 26-letter frequency tuple seen so far to the exact list of all strings among `strs[0..i-1]` having that frequency signature.
- **Transition / Progression:** For each `word` in `strs`, count its letters in a fresh `[0] * 26` array, freeze it via `tuple(counts)`, and append `word` to `groups[key]`. Order of iteration does not affect correctness since bucket order is arbitrary.

---

## 6. Visual Dry Run
Tracing **Example 1**: `strs = ["eat", "tea", "tan", "ate", "nat", "bat"]`. (Showing only non-zero slots of the 26-tuple for readability.)

```text
Step | word  | Non-zero counts in 26-tuple | groups after step
-----+-------+-----------------------------+----------------------------------------------
  1  | "eat" | (a:1, e:1, t:1)             | { aet: ["eat"] }
  2  | "tea" | (a:1, e:1, t:1)  [MATCH!]   | { aet: ["eat", "tea"] }
  3  | "tan" | (a:1, n:1, t:1)             | { aet: ["eat", "tea"], ant: ["tan"] }
  4  | "ate" | (a:1, e:1, t:1)  [MATCH!]   | { aet: ["eat", "tea", "ate"], ant: ["tan"] }
  5  | "nat" | (a:1, n:1, t:1)  [MATCH!]   | { aet: ["eat", "tea", "ate"], ant: ["tan", "nat"] }
  6  | "bat" | (a:1, b:1, t:1)             | { aet: [..], ant: [..], abt: ["bat"] }

Final output: [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
```

---

## 7. Implementation Blueprint
1. **Initialize:** Create `groups = defaultdict(list)` mapping each 26-element count tuple to its list of matching words.
2. **Main loop:** Iterate through each `word` in `strs`.
3. **Update / Transition:**
   - Allocate a fresh zeroed array `counts` of length `26`.
   - For each character `char` in `word`, increment `counts[ord(char) - ord("a")]`.
   - Convert `counts` to `tuple(counts)` and append `word` to `groups[key]`.
4. **Finalize:** Return `list(groups.values())`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Empty strings (`[""]` or `["", ""]`): every empty string produces the all-zero 26-tuple `(0, 0, ..., 0)`, grouping all empty strings together (`[[""]]` or `[["", ""]]`).
  - Single string (`["a"]`): returns `[["a"]]`.
  - Identical duplicate words (`["abc", "abc"]`): both must appear in the same group (`[["abc", "abc"]]`).
  - Repeated characters in one word (`["aab", "abb"]`): `aab` gives `(a:2, b:1)` while `abb` gives `(a:1, b:2)` — stays cleanly separated.
- **Implementation traps:**
  - **Unhashable key (`TypeError`):** Using `counts` (a `list`) or `Counter(word)` (a `dict` subclass) directly as a dictionary key raises `TypeError`; always convert `counts` to `tuple(counts)`.
  - **Reusing the `counts` list across iterations:** Creating `counts = [0] * 26` outside the outer loop accumulates counts from previous words — always initialize a fresh list per word.
  - **Forgetting `list(...)` on `groups.values()`:** `groups.values()` returns a `dict_values` view, not a `list`; wrap it in `list(groups.values())`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `242. Valid Anagram` | `run 242` | Pairwise version of this problem — compares the frequency signatures of just two strings. |
| `438. Find All Anagrams in a String` | Not in repo | Uses the same 26-element frequency array, maintained incrementally across a sliding window. |
| `890. Find and Replace Pattern` | Not in repo | Same canonical-signature pattern, mapping each word to its first-appearance index pattern instead of letter counts. |
| `1657. Determine if Two Strings Are Close` | Not in repo | Compares character sets and sorted frequency multisets rather than exact letter-to-count mappings. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is the 26-element frequency tuple `O(n · k)` while the sorted-string key is `O(n · k log k)`? When would you prefer the sorted-string key?
2. Why can't you use `counts` (a Python `list`) directly as a dictionary key, and what do you wrap it in instead?
3. Give a pair of non-anagram strings that collide if you try to key by the sum of character ASCII codes.

</details>
