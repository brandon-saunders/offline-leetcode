# 125. Valid Palindrome

Easy

Ignore every character that is not a letter or a digit, and compare letters without regard to case. Return whether the remaining sequence reads identically forward and backward. An empty remaining sequence is a palindrome.

## Examples

### Example 1
**Input:** `s = "A man, a plan, a canal: Panama"`  
**Output:** `true`  
**Explanation:** The retained lowercase sequence is `amanaplanacanalpanama`.

### Example 2
**Input:** `s = "race a car"`  
**Output:** `false`  
**Explanation:** The retained sequence `raceacar` is not symmetric.

### Example 3
**Input:** `s = " "`  
**Output:** `true`  
**Explanation:** Removing the space leaves the empty sequence.

## Constraints

- `1 <= len(s) <= 2 * 10^5`
- `s` contains only printable ASCII characters.

*Sources: [LeetCode](https://leetcode.com/problems/valid-palindrome/) and [public statement mirror](https://leetcode.doocs.org/en/lc/125/). Examples and bounds verified against the pinned mirror.*
