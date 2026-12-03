# 3. Longest Substring Without Repeating Characters

Difficulty: Medium

Return the greatest length of a contiguous substring of `s` in which no character occurs twice. A subsequence, which can skip positions, does not qualify.

## Example 1

**Input:** `s = "abcabcbb"`

**Output:** `3`

**Explanation:** The substring `abc` has length 3; `bca` and `cab` also attain that length.

## Example 2

**Input:** `s = "bbbbb"`

**Output:** `1`

**Explanation:** A single `b` is the longest possible choice.

## Example 3

**Input:** `s = "pwwkew"`

**Output:** `3`

**Explanation:** `wke` has length 3. `pwke` is not contiguous and is not a valid choice.

## Constraints

- `0 <= len(s) <= 10^5`.
- Characters may be English letters, digits, symbols, or spaces.

Source: [LeetCode](https://leetcode.com/problems/longest-substring-without-repeating-characters/) · [public statement mirror](https://leetcode.doocs.org/en/lc/3/). Examples and constraints verified against the pinned public statement.
