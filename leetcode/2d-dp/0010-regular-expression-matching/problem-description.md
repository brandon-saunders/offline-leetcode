# 10. Regular Expression Matching

Hard

Given a string `s` and a pattern `p`, return whether `p` matches **all of** `s`. Matching only a substring is not enough.

A lowercase letter in `p` matches that same letter in `s`. The pattern also supports two special characters:

| Character | Meaning |
| --- | --- |
| `.` | Matches any one character. |
| `*` | Allows zero or more matches of the preceding letter or `.`. |

### Example 1

**Input:** `s = "aa", p = "a"`

**Output:** `false`

**Explanation:** The single `a` in the pattern leaves a character unmatched.

### Example 2

**Input:** `s = "aa", p = "a*"`

**Output:** `true`

**Explanation:** `a*` can account for both occurrences of `a`.

### Example 3

**Input:** `s = "ab", p = ".*"`

**Output:** `true`

**Explanation:** `.*` can match any number of characters, including these two different letters.

### Constraints

- `1 <= len(s) <= 20`.
- `1 <= len(p) <= 20`.
- `s` contains only lowercase English letters.
- `p` contains only lowercase English letters, `.`, and `*`.
- Each `*` follows a valid element it can repeat: a letter or `.`.

<!-- Source: https://leetcode.com/problems/regular-expression-matching/description/ -->
