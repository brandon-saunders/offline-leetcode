# 424. Longest Repeating Character Replacement

Difficulty: Medium

You may replace at most `k` positions in `s`, changing each chosen character to any uppercase English letter. Return the greatest length of a contiguous substring that can be made entirely one letter using that budget.

## Example 1

**Input:** `s = "ABAB", k = 2`

**Output:** `4`

**Explanation:** Replace both `A`s with `B`s, or both `B`s with `A`s.

## Example 2

**Input:** `s = "AABABBA", k = 1`

**Output:** `4`

**Explanation:** Changing the middle `A` to `B` produces `AABBBBA`, which contains a run of four `B`s. Other optimal choices also exist.

## Constraints

- `1 <= len(s) <= 10^5`.
- `s` contains only uppercase English letters.
- `0 <= k <= len(s)`.

Source: [LeetCode](https://leetcode.com/problems/longest-repeating-character-replacement/) · [public statement mirror](https://leetcode.doocs.org/en/lc/424/). Examples and constraints verified against the pinned public statement.
