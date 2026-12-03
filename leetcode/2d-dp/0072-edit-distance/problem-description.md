# 72. Edit Distance

Medium

Return the fewest single-character operations needed to change `word1` into
`word2`. Each operation may insert a character, delete a character, or replace
one character with another. Each operation costs one.

### Example 1
**Input:** `word1 = "horse", word2 = "ros"`  
**Output:** `3`  
**Explanation:** One optimal sequence is `horse -> rorse -> rose -> ros`: replace `h`, delete the second `r`, then delete `e`.

### Example 2
**Input:** `word1 = "intention", word2 = "execution"`  
**Output:** `5`  
**Explanation:** `intention -> inention -> enention -> exention -> exection -> execution` uses one deletion, three replacements, and one insertion.

### Constraints
- `0 <= len(word1), len(word2) <= 500`.
- Both strings contain only lowercase English letters.

Source: [LeetCode](https://leetcode.com/problems/edit-distance/); [public statement mirror](https://leetcode.doocs.org/en/lc/72/).
