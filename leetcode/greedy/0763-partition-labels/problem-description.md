# 763. Partition Labels

Medium

Split `s` into as many nonempty contiguous parts as possible, with each letter occurring in at most one part. Concatenating the parts in order must recover `s`. Return the lengths of the parts in their original order.

For instance, `"ababcc"` may be split as `["abab", "cc"]`. Splitting it as `["aba", "bcc"]` or `["ab", "ab", "cc"]` is invalid because a letter would occur in more than one part.

### Example 1

**Input:** `s = "ababcbacadefegdehijhklij"`

**Output:** `[9,7,8]`

**Explanation:** The parts are `"ababcbaca"`, `"defegde"`, and `"hijhklij"`. Combining the first two would be valid but would not maximize the number of parts.

### Example 2

**Input:** `s = "eccbbbbdec"`

**Output:** `[10]`

## Constraints

- `1 <= s.length <= 500`
- `s` contains only lowercase English letters.

Source: [LeetCode statement](https://leetcode.com/problems/partition-labels/); verified against the [pinned public mirror](https://leetcode.doocs.org/en/lc/763/).
