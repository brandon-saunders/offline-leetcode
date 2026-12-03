# Solution: Design Add and Search Words Data Structure

## Baseline
- Store inserted words in a trie where each node maps characters to child nodes and marks complete words with a terminal flag.
- In `addWord`, walk character by character from the root, creating missing child nodes, and mark the final node as terminal.
- In `search`, run DFS from the root tracking the current trie node and index in `word`.
- On a literal character, follow only that single child edge; on a `.` wildcard, branch into every child edge and return `True` as soon as any branch succeeds.
- When the index reaches `len(word)`, return whether the current node is marked terminal.

## Complexity
**Time**: O(L) for `addWord`; O(26^d · L) worst-case for `search`
- `addWord` traverses or creates one trie node per character in the length-`L` word.
- Without wildcards, `search` follows a single path in O(L) time.
- Each `.` wildcard (up to `d` dots) can branch into at most 26 children, bounding worst-case search work by O(26^d · L).

```python
if ch == ".":
    return any(dfs(i + 1, child) for child in node.children.values())  # Up to 26 branches
if ch not in node.children:
    return False
return dfs(i + 1, node.children[ch])  # Single O(1) transition
```

**Space**: O(S) for the trie; O(L) auxiliary space per `search`
- Storing words with `S` total characters allocates at most `S` trie nodes.
- DFS recursion depth is bounded by the query length `L`, requiring O(L) call stack space.

```python
class _TrieNode:
    def __init__(self):
        self.children = {}  # At most S nodes total across all inserted words
        self.is_end = False
```

## Code
<details>
<summary>Brute Force</summary>

```python
from collections import defaultdict


class WordDictionary:
    def __init__(self):
        # Group words by length to skip impossible matches quickly
        self.words_by_len = defaultdict(list)

    def addWord(self, word: str) -> None:
        self.words_by_len[len(word)].append(word)

    def search(self, word: str) -> bool:
        # Compare query against every stored word of the same length
        for candidate in self.words_by_len[len(word)]:
            if all(q == "." or q == c for q, c in zip(word, candidate)):
                return True
        return False

# Time:  O(1) for addWord; O(n · L) for search across n stored words of length L
# Space: O(S) — stores all inserted characters across n words
```

</details>

<details>
<summary>Optimized: Trie with DFS</summary>

```python
class _TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self):
        self.children = {}
        self.is_end = False


class WordDictionary:
    def __init__(self):
        self.root = _TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = _TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        def dfs(index: int, node: _TrieNode) -> bool:
            if index == len(word):
                return node.is_end

            ch = word[index]
            if ch == ".":
                # Wildcard matches any existing child character
                return any(dfs(index + 1, child) for child in node.children.values())

            if ch not in node.children:
                return False
            return dfs(index + 1, node.children[ch])

        return dfs(0, self.root)

# Time:  O(L) for addWord; O(26^d · L) worst-case for search with d wildcards
# Space: O(S) for the trie (S total characters) plus O(L) recursion stack
```

</details>
