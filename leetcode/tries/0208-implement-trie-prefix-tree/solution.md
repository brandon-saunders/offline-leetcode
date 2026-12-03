# Solution: Implement Trie (Prefix Tree)

## Baseline
- Represent the trie as a tree of nodes where each node maps characters to child nodes and stores an `is_end` boolean marking complete words.
- For `insert(word)`, walk character by character from the root, creating missing child nodes as needed, and set `is_end = True` on the final node.
- For `search(word)`, walk the characters of `word` and return `True` only if every character exists and the final node has `is_end == True`.
- For `startsWith(prefix)`, walk the characters of `prefix` and return `True` as long as every character edge exists.

## Complexity
**Time**: O(L)
- Each `insert`, `search`, and `startsWith` call walks at most `L` characters (the length of `word` or `prefix`) with O(1) expected dictionary lookup per character.

```python
curr = self.root
for ch in word:                        # O(L) steps, O(1) dict lookup per character
    if ch not in curr.children:
        curr.children[ch] = TrieNode()
    curr = curr.children[ch]
```

**Space**: O(S)
- Across all insertions, the trie stores at most one node per inserted character, where `S` is the total number of characters across all inserted words (shared prefixes reduce actual usage).
- `search` and `startsWith` use O(1) auxiliary space, and `insert` allocates at most O(L) new nodes.

```python
class TrieNode:
    def __init__(self):
        self.children: dict[str, TrieNode] = {}  # At most S nodes total across the trie
        self.is_end: bool = False
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Trie:
    def __init__(self):
        self.words: set[str] = set()

    def insert(self, word: str) -> None:
        self.words.add(word)

    def search(self, word: str) -> bool:
        return word in self.words

    def startsWith(self, prefix: str) -> bool:
        # Linearly scan all stored words to check for a matching prefix
        return any(word.startswith(prefix) for word in self.words)

# Time:  O(L) for insert/search; O(N · L) for startsWith where N is stored word count and L is prefix length
# Space: O(S) — stores all inserted words with total length S without sharing prefixes
```

</details>

<details>
<summary>Optimized: Trie (Prefix Tree)</summary>

```python
class TrieNode:
    def __init__(self):
        self.children: dict[str, TrieNode] = {}
        self.is_end: bool = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]
        curr.is_end = True

    def _walk(self, text: str) -> TrieNode | None:
        curr = self.root
        for ch in text:
            if ch not in curr.children:
                return None
            curr = curr.children[ch]
        return curr

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_end

    def startsWith(self, prefix: str) -> bool:
        return self._walk(prefix) is not None

# Time:  O(L) per operation — walks at most L characters with O(1) dictionary lookups
# Space: O(S) total — at most one node per inserted character across all words (O(1) per query)
```

</details>
