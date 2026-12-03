# 1143. Longest Common Subsequence

Medium

Return the length of the longest sequence that is a subsequence of both `text1` and `text2`. Return `0` if they share no nonempty subsequence.

A subsequence is formed by deleting zero or more characters while preserving the order of the retained characters. They need not remain adjacent: `"ace"` is a subsequence of `"abcde"`.

### Example 1

**Input:** `text1 = "abcde", text2 = "ace"`  
**Output:** `3`  
**Explanation:** `"ace"` is a longest common subsequence.

### Example 2

**Input:** `text1 = "abc", text2 = "abc"`  
**Output:** `3`  
**Explanation:** The entire string `"abc"` is common to both.

### Example 3

**Input:** `text1 = "abc", text2 = "def"`  
**Output:** `0`  
**Explanation:** The strings have no shared character.

## Constraints

- `1 <= len(text1), len(text2) <= 1000`.
- Both strings contain only lowercase English letters.

## Sources

Specification and examples verified against [LeetCode](https://leetcode.com/problems/longest-common-subsequence/) and its [public statement mirror](https://leetcode.doocs.org/en/lc/1143/).
