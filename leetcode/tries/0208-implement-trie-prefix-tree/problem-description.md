# 208. Implement Trie (Prefix Tree)

Medium

Implement a prefix-tree dictionary with these operations:

- `Trie()` creates an empty dictionary.
- `insert(word)` adds a word; inserting it again does not remove anything.
- `search(word)` returns whether that complete word has been inserted.
- `startsWith(prefix)` returns whether at least one inserted word begins with `prefix`.

### Example 1

**Input:** operations and arguments below.

| Operation | Arguments | Output |
| --- | --- | --- |
| `Trie` | `[]` | `null` |
| `insert` | `["apple"]` | `null` |
| `search` | `["apple"]` | `true` |
| `search` | `["app"]` | `false` |
| `startsWith` | `["app"]` | `true` |
| `insert` | `["app"]` | `null` |
| `search` | `["app"]` | `true` |

**Output:** `[null, null, true, false, true, null, true]`

**Explanation:** A prefix is not automatically a complete stored word: `"app"` becomes a word only after its own insertion.

### Constraints

- `1 <= len(word), len(prefix) <= 2000`.
- Words and prefixes contain only lowercase English letters.
- There are at most `3 * 10^4` total calls to `insert`, `search`, and `startsWith`.

Source: [LeetCode](https://leetcode.com/problems/implement-trie-prefix-tree/) · [public statement mirror](https://leetcode.doocs.org/en/lc/208/).
