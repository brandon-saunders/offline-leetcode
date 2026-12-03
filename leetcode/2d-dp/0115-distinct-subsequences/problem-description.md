# 115. Distinct Subsequences

Hard

Count the subsequences of `s` whose characters, in order, spell `t`. A subsequence
is obtained by deleting zero or more positions without reordering the remaining
characters. Different choices of kept positions count separately, even when they
produce the same text.

The answer is guaranteed to fit in a signed 32-bit integer.

### Example 1
**Input:** `s = "rabbbit", t = "rabbit"`  
**Output:** `3`  
**Explanation:** Of the three consecutive `b` positions, keep any two.

### Example 2
**Input:** `s = "babgbag", t = "bag"`  
**Output:** `5`  
**Explanation:** The five choices of zero-based source indices are `(0,1,3)`, `(0,1,6)`, `(0,5,6)`, `(2,5,6)`, and `(4,5,6)`.

### Constraints
- `1 <= len(s), len(t) <= 1000`.
- `s` and `t` consist of English letters (uppercase and lowercase are distinct).

Source: [LeetCode](https://leetcode.com/problems/distinct-subsequences/); [public statement mirror](https://leetcode.doocs.org/en/lc/115/).
