# 678. Valid Parenthesis String

Medium

The string `s` contains only `(`, `)`, and `*`. Each `*` may independently stand for `(`, `)`, or nothing.

Return whether some choices for the stars make a valid parenthesis string: every opening parenthesis is matched to a later closing parenthesis, and every closing parenthesis has a matching earlier opening parenthesis.

### Example 1

**Input:** `s = "()"`

**Output:** `true`

### Example 2

**Input:** `s = "(*)"`

**Output:** `true`

**Explanation:** The star can be empty.

### Example 3

**Input:** `s = "(*))"`

**Output:** `true`

**Explanation:** The star can be an opening parenthesis.

### Example 4

**Input:** `s = "("`

**Output:** `false`

## Constraints

- `1 <= s.length <= 100`
- `s[i]` is `(`, `)`, or `*`.

Source: [LeetCode statement](https://leetcode.com/problems/valid-parenthesis-string/); verified against the [pinned public mirror](https://leetcode.doocs.org/en/lc/678/).
