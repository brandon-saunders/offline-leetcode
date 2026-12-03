# 567. Permutation in String

Difficulty: Medium

Return `True` if some contiguous substring of `s2` is a permutation of `s1`, and `False` otherwise. A permutation preserves every character's multiplicity; the matching characters cannot be separated by skipped positions.

## Example 1

**Input:** `s1 = "ab", s2 = "eidbaooo"`

**Output:** `true`

**Explanation:** The contiguous substring `ba` is a permutation of `ab`.

## Example 2

**Input:** `s1 = "ab", s2 = "eidboaoo"`

**Output:** `false`

**Explanation:** There is no length-two substring containing both required letters.

## Constraints

- `1 <= len(s1), len(s2) <= 10^4`.
- Both strings contain only lowercase English letters.

Source: [LeetCode](https://leetcode.com/problems/permutation-in-string/) · [public statement mirror](https://leetcode.doocs.org/en/lc/567/). Examples and constraints verified against the pinned public statement.
