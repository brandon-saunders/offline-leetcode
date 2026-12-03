# 139. Word Break

Medium

Decide whether the entire string `s` can be divided into one or more consecutive words from `wordDict`. Return a boolean. Dictionary words may be used more than once; there is no requirement to use every dictionary entry.

### Example 1
**Input:** `s = "leetcode", wordDict = ["leet", "code"]`  
**Output:** `true`  
**Explanation:** Use `"leet code"`.

### Example 2
**Input:** `s = "applepenapple", wordDict = ["apple", "pen"]`  
**Output:** `true`  
**Explanation:** Use `"apple pen apple"`, reusing `"apple"`.

### Example 3
**Input:** `s = "catsandog", wordDict = ["cats", "dog", "sand", "and", "cat"]`  
**Output:** `false`

## Constraints

- `1 <= len(s) <= 300`
- `1 <= len(wordDict) <= 1000`
- `1 <= len(wordDict[i]) <= 20`
- The string and every dictionary word contain only lowercase English letters.
- Dictionary entries are distinct.

---
Sources: [LeetCode](https://leetcode.com/problems/word-break/) · [Public statement mirror](https://leetcode.doocs.org/en/lc/139/). Statement and examples verified against the pinned public mirror; wording is original.
