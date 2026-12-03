# Preface: 208. Implement Trie (Prefix Tree)

> **Topic:** `tries` · **Difficulty:** Medium · **Core Pattern:** Prefix Tree (Trie)

---

## 1. Prerequisites & Core Concepts
### Trie (Prefix Tree)
- **What it is:** A rooted tree where each edge represents a single character and every path from the root down to a node spells out a prefix of one or more stored strings.
- **How it works:** Words that begin with the same letters share the exact same upper nodes and branches. Instead of hashing or scanning whole strings, you step down one edge per character, so lookup time depends only on the query length `L` and never on the number of stored words `N`. Because a prefix of a stored word is not necessarily a stored word itself, each node carries a boolean terminal flag (`is_end`).
- **Key operations & costs:**
  - `insert(word)`: Walk `L` characters, creating missing child nodes, then mark the final node as terminal — `O(L)` time, `O(L)` worst-case new nodes.
  - `search(word)`: Walk `L` characters and verify the final node exists *and* has `is_end == True` — `O(L)` time, `O(1)` auxiliary space.
  - `startsWith(prefix)`: Walk `L` characters and verify every character edge exists (ignoring `is_end`) — `O(L)` time, `O(1)` auxiliary space.
  - Total space: `O(S)` where `S` is the total number of characters across all inserted words (often much less when prefixes overlap).
- **Python toolkit:** Uses Python built-ins only — no standard-library imports required.
  - Custom `TrieNode` class holding `self.children: dict[str, TrieNode] = {}` and `self.is_end: bool = False` keeps node structure explicit and readable (`O(1)` expected child lookup without allocating 26 empty slots per node).
  - Alternatively, a fixed-size list of length 26 indexed by `ord(ch) - ord('a')` gives `O(1)` array access, at the cost of higher memory per node when branching is sparse.
  - Extracting a private helper `_walk(text)` that returns the landing node or `None` lets `search` and `startsWith` share identical traversal logic cleanly.

---

## 2. Problem Reframing
- **In plain English:** Build an in-memory string dictionary that supports adding lowercase words, checking exact word membership, and checking whether any stored word begins with a given prefix. Re-inserting an existing word is a no-op.
- **Input → Output:** A sequence of `Trie()`, `insert(word)`, `search(word)`, and `startsWith(prefix)` calls → `None` for constructor/insert, and `bool` (`True`/`False`) for `search` and `startsWith`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| Explicitly asks for both exact `search(word)` and `startsWith(prefix)` | A plain hash set handles exact search in `O(L)` but cannot check arbitrary prefixes without scanning all words |
| `1 <= len(word), len(prefix) <= 2000` and up to `3 * 10^4` total calls | Per-operation cost must be `O(L)` rather than `O(N · L)` across all stored words |
| Alphabet restricted to 26 lowercase English letters | Each node has a tiny bounded branching factor (`<= 26`), keeping child lookups `O(1)` and memory compact |
| "A prefix is not automatically a complete stored word" | Every node needs an explicit end-of-word marker (`is_end`), not just existence in the tree |

**What this rules out:**
- **Plain Hash Set (`set[str]`):** Exact lookup is `O(L)`, but `startsWith(prefix)` degrades to `O(N · L)` linear scanning over every stored word.
- **Storing all prefixes in a second Hash Set:** Inserts of length `2000` would slice and hash up to `2000` substrings per word (`O(L^2)` time and memory per insert), blowing up memory and runtime when `L = 2000`.
- **Sorted list + Binary Search (`bisect`):** Querying prefixes takes `O(L log N)`, but inserting into a dynamic list is `O(N)` due to shifting elements.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Keep a `set` of inserted words for `insert` and `search`, and implement `startsWith(prefix)` with `any(w.startswith(prefix) for w in words)` (or pre-store every prefix slice `word[:i]` in a `prefixes` set).
- **Counterexample / Bottleneck:**
  - *Linear scan bottleneck:* Insert `15,000` distinct words of length `2000` that all start with `'a'`, then call `startsWith("b")` `15,000` times. Each call scans all `15,000` words (`~2.25 * 10^8` comparisons), timing out.
  - *All-prefixes set bottleneck:* Inserting just `1,000` distinct words of length `2000` creates up to `2 * 10^6` sliced prefix strings with total length `~1,000 * (2000 * 2001 / 2) ≈ 2 * 10^9` characters — immediate Memory Limit / Time Limit Exceeded.
  - *Correctness trap (forgetting `is_end`):* After `insert("apple")`, the path `root → 'a' → 'p' → 'p'` exists in the trie. Checking only node existence would wrongly return `True` for `search("app")`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Represent every word implicitly as a path from a single sentinel `root` node rather than storing characters inside nodes as strings. Every prefix of every inserted word automatically corresponds to a unique node at depth `len(prefix)`.
- **State / Invariant:**
  - Each `TrieNode` represents the unique prefix formed by the edge labels from `root` to that node.
  - `node.children[ch]` exists if and only if at least one inserted word has the current prefix followed by `ch`.
  - `node.is_end == True` if and only if the exact string spelled from `root` to `node` was previously passed to `insert`.
- **Transition / Progression:**
  - Every operation starts at `curr = self.root` and processes the input string left-to-right, character by character.
  - `insert` creates missing edges on demand and flips `curr.is_end = True` on the final node (never unsetting it on subsequent inserts).
  - `_walk(text)` follows existing edges strictly; the first missing character immediately terminates traversal and signals `None`.

---

## 6. Visual Dry Run
Tracing Example 1: `insert("apple")`, `search("apple")`, `search("app")`, `startsWith("app")`, `insert("app")`, `search("app")`.

```text
Step 1: insert("apple")
  (root) -a-> (a) -p-> (p) -p-> (p) -l-> (l) -e-> (e)*    [* means is_end = True]

Step 2: search("apple")
  _walk("apple"): root -> a -> p -> p -> l -> e  (exists, is_end = True)  => True

Step 3: search("app")
  _walk("app"):   root -> a -> p -> p            (exists, is_end = False) => False
  Key decision: node exists, so it IS a prefix, but is_end is False so it is NOT a word.

Step 4: startsWith("app")
  _walk("app"):   root -> a -> p -> p            (node is not None)       => True

Step 5: insert("app")
  Walk existing path root -> a -> p -> p (no new nodes created), mark is_end = True:
  (root) -a-> (a) -p-> (p) -p-> (p)* -l-> (l) -e-> (e)*

Step 6: search("app")
  _walk("app"):   root -> a -> p -> p            (exists, is_end = True)  => True
```

---

## 7. Implementation Blueprint
1. **Initialize:** Define a `TrieNode` holding an empty `children` dictionary and `is_end = False`. In `Trie.__init__`, create a single sentinel `self.root = TrieNode()`.
2. **Insert (`insert(word)`):** Start a cursor at `self.root`. For each character `ch` in `word`, if `ch` is absent from `curr.children`, attach a new `TrieNode()`. Advance `curr` to `curr.children[ch]`. After the loop, set `curr.is_end = True`.
3. **Shared traversal helper (`_walk(text)`):** Start at `self.root`. For each character `ch` in `text`, if `ch` is not in `curr.children`, return `None` immediately; otherwise advance `curr` to `curr.children[ch]`. Return `curr` after the loop finishes.
4. **Finalize queries:**
   - `search(word)`: Call `_walk(word)` and return `True` only when the returned node is not `None` and its `is_end` flag is `True`.
   - `startsWith(prefix)`: Call `_walk(prefix)` and return whether the returned node is not `None`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Querying an empty trie (`search("a")`, `startsWith("a")` before any insert) must safely return `False`.
  - Single-character words and prefixes (`len == 1`), e.g., `insert("a")`, `search("a") -> True`, `search("ab") -> False`.
  - Inserting a shorter word after a longer word that shares its prefix (`"apple"` then `"app"`), and vice versa (`"app"` then `"apple"`): neither should overwrite the other's `is_end` flag or children.
  - Inserting the same word twice: idempotent (`is_end` stays `True`, existing children remain untouched).
- **Implementation traps:**
  - **Mutating the trie during `search` or `startsWith`:** Using `dict.setdefault` or `defaultdict` inside read-only lookups accidentally inserts empty child nodes, corrupting future `startsWith` queries into returning `True` for nonexistent prefixes.
  - **Shared mutable default in `TrieNode`:** Writing `children={}` as a default parameter in `__init__` causes all nodes to share the same dictionary. Always initialize `self.children = {}` inside the constructor body.
  - **Returning `node.is_end` without checking `node is not None`:** Raises `AttributeError` when `_walk` hits a missing edge.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `211. Design Add and Search Words Data Structure` | `run 211` | Same trie structure, but `search` adds `.` wildcards requiring DFS branching over children |
| `648. Replace Words` | Not in repo | Uses a trie to stop at the *first* (shortest) `is_end` node encountered while scanning each word |
| `1268. Search Suggestions System` | Not in repo | Extends prefix lookup from a boolean check to returning up to 3 lexicographically smallest words per prefix |
| `745. Prefix and Suffix Search` | Not in repo | Combines prefix and suffix queries in a trie by indexing transformed `suffix#word` keys |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does `startsWith("app")` return `True` while `search("app")` returns `False` right after `insert("apple")`, and what single field enforces that distinction?
2. Why does using `defaultdict` or `setdefault` inside `_walk` break `startsWith` correctness?
3. What is the time and space complexity of `insert`, `search`, and `startsWith` in terms of query length `L` and total inserted characters `S`, and why does this beat storing all prefixes in a hash set when `L = 2000`?

</details>
