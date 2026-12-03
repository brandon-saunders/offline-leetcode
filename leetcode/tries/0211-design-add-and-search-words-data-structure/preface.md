# Preface: 211. Design Add and Search Words Data Structure

> **Topic:** `tries` · **Difficulty:** Medium · **Core Pattern:** Trie + Wildcard DFS

---

## 1. Prerequisites & Core Concepts
### Trie (Prefix Tree)
- **What it is:** A rooted tree where edges represent lowercase characters and paths from the root spell prefixes of stored words, with a boolean `is_end` flag marking complete words.
- **How it works:** Words sharing a prefix share the same path from the root, so adding a word or checking an exact literal prefix takes time proportional only to the word length `L`.
- **Key operations & costs:**
  - `addWord(word)`: Walk/create `L` nodes from root and mark `is_end = True` — `O(L)` time.
  - Exact lookup (no wildcards): Walk one child per character — `O(L)` time.
  - Total space: `O(S)` across `S` total inserted characters.

### Depth-First Search (DFS) with Branching
- **What it is:** Recursive exploration of a tree where each call holds a position `(index, node)` representing "match `word[index:]` starting from trie `node`."
- **How it works:** At a literal character `ch`, DFS takes at most one deterministic edge (`node.children[ch]`). At a `.` wildcard, DFS tries every existing child edge in `node.children.values()` and short-circuits to `True` as soon as any branch succeeds.
- **Key operations & costs:**
  - Worst-case `search(word)` with `d` dots: `O(26^d · L)` time (here `d <= 2`, so at most `26^2 = 676` branches).
  - Recursion call stack: `O(L)` auxiliary space (`L <= 25`).
- **Python toolkit:** Uses Python built-ins only — no standard-library imports required.
  - `__slots__ = ("children", "is_end")` on `_TrieNode` removes per-instance `__dict__` overhead, cutting memory and speeding up attribute access when thousands of trie nodes exist.
  - `any(dfs(index + 1, child) for child in node.children.values())` evaluates child branches lazily and short-circuits immediately on the first `True`.

---

## 2. Problem Reframing
- **In plain English:** Design a word dictionary that supports inserting lowercase words and querying whether any stored word matches a pattern of the exact same length, where `.` acts as a single-character wildcard matching any letter.
- **Input → Output:** Calls to `WordDictionary()`, `addWord(word)`, and `search(word)` → `None` for init/add, and `bool` indicating whether at least one inserted word matches the entire pattern.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| Dynamic `addWord` interleaved with `search` queries | Needs an incremental index structure (Trie) rather than a one-shot offline preprocessing pass |
| `.` matches *exactly one* arbitrary letter (fixed length, no `*`) | Every query character advances exactly one level deeper in the trie — simple DFS without DP |
| `1 <= len(word) <= 25`, at most `10^4` calls, and **at most two dots** per query | Branching factor on `.` is at most 26, so `26^2 = 676` branches is tiny while `O(N · L)` linear scanning over `10^4` words is much slower |
| Stored words share prefixes (e.g., `"bad"`, `"bat"`, `"bar"`) | A trie collapses shared prefixes and fails fast on mismatched literals before reaching deeper characters |

**What this rules out:**
- **Regex / DP Pattern Matching (`*` + `.`):** There is no zero-or-more `*` operator, so each character consumes exactly one level; 2D DP (`O(L1 · L2)`) is unnecessary.
- **Plain Hash Set (`set[str]`):** Cannot answer wildcard queries like `".ad"` without enumerating all `26^d` concrete strings (which is wasteful when the dictionary is sparse or only a few letters actually appear at that position in the trie).
- **Pre-indexing every wildcard variant on `addWord`:** For `len(word) == 25`, storing all 1-dot and 2-dot patterns adds `1 + 25 + 300 = 326` keys per word, inflating `addWord` time and memory by `> 300x`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Store words in a list (or bucketed by length in `defaultdict(list)`) and scan every same-length candidate character by character on `search`.
- **Counterexample / Bottleneck:**
  - *Scan bottleneck:* Add `5,000` distinct words of length `25` that all start with `'a'` (e.g., `"aaaaaaaaaaaaaaaaaaaaaaaab"` through `"aaaaaaaaaaaaaaaaaaaaazzzz"`), then run `5,000` queries of `"z" + "a" * 22 + ".."` (length `25`, `2` dots). The bucketed scan inspects all `5,000` same-length words on every query (`~2.5 * 10^7` word checks), whereas the trie fails on the very first character `'z'` in `O(1)` time!
  - *Correctness trap (prefix vs. full-word match):* Suppose `"badge"` is inserted and you query `"b.."`. After matching 3 levels (`root → b → a → d`), DFS stops at `index == 3`, where `node.is_end` is `False`. Returning `True` simply because `index == len(word)` was reached would falsely report a match.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** A trie turns wildcard matching into a guided tree walk. Literal letters prune immediately to 0 or 1 child, while `.` only explores characters that *actually exist* in the dictionary at that prefix — never all 26 letters blindly.
- **State / Invariant:**
  - `dfs(index, node)` returns `True` if and only if there is a path starting from `node` that matches the suffix `word[index:]` and lands on a trie node with `is_end == True`.
  - Depth of `node` from `self.root` always equals `index`.
- **Transition / Progression:**
  - **Base case (`index == len(word)`):** Every character of the query has been matched; return `node.is_end`.
  - **Wildcard (`word[index] == '.'`):** Try `dfs(index + 1, child)` for each `child` in `node.children.values()`. Return `True` on the first match, else `False`.
  - **Literal (`word[index] != '.'`):** If `word[index]` is missing from `node.children`, return `False` immediately; otherwise recurse on `dfs(index + 1, node.children[ch])`.

---

## 6. Visual Dry Run
Tracing Example 1 after `addWord("bad")`, `addWord("dad")`, `addWord("mad")`:

```text
Trie structure (* marks is_end = True):
             (root)
          /    |    \
         b     d     m
         |     |     |
        (b)   (d)   (m)
         |     |     |
         a     a     a
         |     |     |
        (a)   (a)   (a)
         |     |     |
         d     d     d
         |     |     |
        (d)*  (d)*  (d)*

Query 1: search("pad")
  dfs(0, root): ch='p' not in {'b','d','m'} -> False immediately.

Query 2: search(".ad")
  dfs(0, root): ch='.' -> branch over existing children ['b', 'd', 'm']
    -> try 'b': dfs(1, node_b): ch='a' -> dfs(2, node_ba): ch='d'
       -> dfs(3, node_bad): index == 3, is_end == True -> returns True!
  Key decision: any() short-circuits here — 'd' and 'm' branches are never even explored.

Query 3: search("b..")
  dfs(0, root):   ch='b' -> node_b
  dfs(1, node_b): ch='.' -> only child 'a' -> node_ba
  dfs(2, node_ba):ch='.' -> only child 'd' -> node_bad
  dfs(3, node_bad): index == 3, is_end == True -> returns True!
```

---

## 7. Implementation Blueprint
1. **Initialize:** Define `_TrieNode` (with `__slots__ = ("children", "is_end")`, empty `children` dict, `is_end = False`). Initialize `WordDictionary` with `self.root = _TrieNode()`.
2. **Add words (`addWord(word)`):** Walk from `self.root` across each character `ch` in `word`, creating a new `_TrieNode` whenever `ch` is absent from `node.children`, then mark `node.is_end = True` at the final node.
3. **Wildcard DFS (`search(word)`):** Define an inner recursive helper `dfs(index, node)`:
   - If `index == len(word)`, return `node.is_end`.
   - Read `ch = word[index]`.
   - If `ch == "."`, return `True` if `dfs(index + 1, child)` succeeds for any `child` in `node.children.values()`, else `False`.
   - Otherwise, if `ch` is not in `node.children`, return `False`; else return `dfs(index + 1, node.children[ch])`.
4. **Finalize:** Kick off and return `dfs(0, self.root)`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Searching before any word is added: `root.children` is empty, so even `search(".")` cleanly returns `False` (`any(...)` over an empty iterable is `False`).
  - Query consisting solely of dots (e.g., `"."`, `".."`): must only return `True` if a word of that exact length was added (not a longer word).
  - Query longer or shorter than all stored words (e.g., stored `"ab"`, query `"a"` or `"abc"` or `"a."` vs `"a.."`): `is_end` prevents shorter prefixes from matching, and empty `children` stops longer queries.
  - Duplicate `addWord` calls: harmless; idempotently keeps `is_end = True`.
- **Implementation traps:**
  - **Returning `False` inside the wildcard loop on the first failing child:** Never write `return dfs(index + 1, child)` directly inside a `for` loop — that aborts after checking only the *first* child! Only return early when a branch returns `True`, and return `False` only after *all* children fail (which `any(...)` handles automatically).
  - **Slicing `word[1:]` in every recursive call:** Creates a new string copy per step (`O(L)` extra work per call). Pass an integer `index` instead.
  - **Checking `index == len(word) - 1` instead of `len(word)`:** Off-by-one bug that either skips checking the last character or inspects the parent node's `is_end`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `208. Implement Trie (Prefix Tree)` | `run 208` | Foundational trie without wildcards; `search` is a single deterministic walk instead of branching DFS |
| `212. Word Search II` | `run 212` | Also combines a trie with DFS backtracking, but branches over 2D grid neighbors rather than wildcard children |
| `648. Replace Words` | Not in repo | Uses a trie for prefix matching, stopping at the shortest terminal node instead of exact full-length matching |
| `10. Regular Expression Matching` | `run 10` | Extends `.` wildcards with `*` (zero-or-more), shifting from trie DFS to 2D dynamic programming |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does a trie handle `search(".ad")` faster in practice than checking all 26 letters `'a'..'z'` or scanning all stored words?
2. What classic bug happens if you write `for child in node.children.values(): return dfs(i + 1, child)` for the `.` case?
3. Why is the worst-case time complexity of `search` written as `O(26^d · L)`, and which problem constraint keeps `26^d` small here?

</details>
