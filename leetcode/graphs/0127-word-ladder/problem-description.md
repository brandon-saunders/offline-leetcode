# 127. Word Ladder

Hard

Find the minimum number of **words** in a transformation from `beginWord` to `endWord`.
Each step changes exactly one letter. Every word after `beginWord`, including `endWord`,
must belong to `wordList`; `beginWord` itself need not be listed. Return `0` if no transformation exists.

## Examples

### Example 1
**Input:** `beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]`

**Output:** `5`

**Explanation:** `hit → hot → dot → dog → cog` contains five words.

### Example 2
**Input:** `beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log"]`

**Output:** `0`

**Explanation:** The final word is absent from the dictionary.

## Constraints

- `1 <= len(beginWord) <= 10`; `endWord` and every dictionary word have this same length.
- `1 <= len(wordList) <= 5000`; dictionary words are distinct.
- All words contain only lowercase English letters.
- `beginWord != endWord`.

---

Sources: [LeetCode](https://leetcode.com/problems/word-ladder/) · [public statement mirror](https://leetcode.doocs.org/en/lc/127/). Statement and examples verified against the pinned public mirror.
