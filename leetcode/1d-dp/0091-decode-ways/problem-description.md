# 91. Decode Ways

Medium

The letters `A` through `Z` are encoded by the decimal strings `"1"` through `"26"`, respectively. Given a digit string `s`, count the ways to split the entire string into valid letter codes. Return `0` if no such split exists. A code cannot start with zero, so `"06"` is not another spelling of `"6"`.

For instance, `"11106"` permits `(1, 1, 10, 6)` → `"AAJF"` and `(11, 10, 6)` → `"KJF"`. The grouping `(1, 11, 06)` is invalid. The answer is guaranteed to fit in a signed 32-bit integer.

### Example 1
**Input:** `s = "12"`  
**Output:** `2`  
**Explanation:** The splits `(1, 2)` and `(12)` decode to `"AB"` and `"L"`.

### Example 2
**Input:** `s = "226"`  
**Output:** `3`  
**Explanation:** `(2, 26)`, `(22, 6)`, and `(2, 2, 6)` decode to `"BZ"`, `"VF"`, and `"BBF"`.

### Example 3
**Input:** `s = "06"`  
**Output:** `0`  
**Explanation:** The initial zero cannot begin a valid code.

## Constraints

- `1 <= len(s) <= 100`
- `s` contains only digits; leading zeros are possible.
- The answer fits in a signed 32-bit integer.

---
Sources: [LeetCode](https://leetcode.com/problems/decode-ways/) · [Public statement mirror](https://leetcode.doocs.org/en/lc/91/). Statement and examples verified against the pinned public mirror; wording is original.
