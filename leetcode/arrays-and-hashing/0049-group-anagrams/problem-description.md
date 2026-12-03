# 49. Group Anagrams

Medium

Partition `strs` into groups of anagrams. Two strings are anagrams if rearranging the characters of one can produce the other, including repeated characters. Every input occurrence must appear in exactly one group. Groups and the strings within a group may be returned in any order.

### Example 1
**Input:** `strs = ["eat","tea","tan","ate","nat","bat"]`  
**Output:** `[["bat"],["nat","tan"],["ate","eat","tea"]]`  
**Explanation:** Each inner list contains strings with the same character multiplicities.

### Example 2
**Input:** `strs = [""]`  
**Output:** `[[""]]`

### Example 3
**Input:** `strs = ["a"]`  
**Output:** `[["a"]]`

## Constraints

- `1 <= len(strs) <= 10^4`
- `0 <= len(strs[i]) <= 100`
- Strings contain only lowercase English letters.

---

Sources: [LeetCode](https://leetcode.com/problems/group-anagrams/); [public statement mirror](https://leetcode.doocs.org/en/lc/49/).
