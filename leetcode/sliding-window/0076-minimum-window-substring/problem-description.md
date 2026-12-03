# 76. Minimum Window Substring

Difficulty: Hard

Find the shortest contiguous substring of `s` that contains all characters of `t`, including their multiplicities. Return that substring, or `""` if none exists. Uppercase and lowercase letters are different. The test inputs guarantee a unique minimum answer when an answer exists.

**Follow-up:** Can you achieve `O(m + n)` time, where `m = len(s)` and `n = len(t)`?

## Example 1

**Input:** `s = "ADOBECODEBANC", t = "ABC"`

**Output:** `"BANC"`

**Explanation:** `BANC` contains each required letter.

## Example 2

**Input:** `s = "a", t = "a"`

**Output:** `"a"`

**Explanation:** The entire source is needed.

## Example 3

**Input:** `s = "a", t = "aa"`

**Output:** `""`

**Explanation:** The source does not contain two copies of `a`.

## Constraints

- `m == len(s)` and `n == len(t)`.
- `1 <= m, n <= 10^5`.
- Both strings contain only uppercase and lowercase English letters.

Source: [LeetCode](https://leetcode.com/problems/minimum-window-substring/) · [public statement mirror](https://leetcode.doocs.org/en/lc/76/). Examples and constraints verified against the pinned public statement.
