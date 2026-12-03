# 97. Interleaving String

Medium

Return whether `s3` can be made by interleaving all characters of `s1` and `s2`,
keeping each source string's internal order. Every source character must be used
exactly once.

Equivalently, split each source into nonempty consecutive pieces and alternate
pieces from the two sources, starting with either source. The numbers of pieces
differ by at most one. Empty sources are allowed, including both sources empty.

### Example 1
**Input:** `s1 = "aabcc", s2 = "dbbca", s3 = "aadbbcbcac"`  
**Output:** `true`

One valid alternating split is shown below; reading the pieces from top to bottom gives `s3`:

| Source | Piece |
| --- | --- |
| `s1` | `aa` |
| `s2` | `dbbc` |
| `s1` | `bc` |
| `s2` | `a` |
| `s1` | `c` |

### Example 2
**Input:** `s1 = "aabcc", s2 = "dbbca", s3 = "aadbbbaccc"`  
**Output:** `false`  
**Explanation:** No merge preserves both source orders.

### Example 3
**Input:** `s1 = "", s2 = "", s3 = ""`  
**Output:** `true`

### Constraints
- `0 <= len(s1), len(s2) <= 100`.
- `0 <= len(s3) <= 200`.
- All three strings contain only lowercase English letters.

**Follow-up:** Can you use only `O(len(s2))` additional memory?

Source: [LeetCode](https://leetcode.com/problems/interleaving-string/); [public statement mirror](https://leetcode.doocs.org/en/lc/97/).
