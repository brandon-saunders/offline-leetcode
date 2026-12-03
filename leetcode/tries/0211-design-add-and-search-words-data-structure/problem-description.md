# 211. Design Add and Search Words Data Structure

Medium

Create a dictionary that supports adding words and checking patterns:

- `WordDictionary()` creates an empty object.
- `addWord(word)` stores `word` for later queries.
- `search(word)` returns whether any stored word matches the entire query. A lowercase letter matches itself; `.` matches exactly one arbitrary letter.

### Example 1

**Input:** operations and arguments below.

| Operation | Arguments | Output |
| --- | --- | --- |
| `WordDictionary` | `[]` | `null` |
| `addWord` | `["bad"]` | `null` |
| `addWord` | `["dad"]` | `null` |
| `addWord` | `["mad"]` | `null` |
| `search` | `["pad"]` | `false` |
| `search` | `["bad"]` | `true` |
| `search` | `[".ad"]` | `true` |
| `search` | `["b.."]` | `true` |

**Output:** `[null, null, null, null, false, true, true, true]`

**Explanation:** `".ad"` matches all three stored words, and `"b.."` matches `"bad"`.

### Constraints

- `1 <= len(word) <= 25` for both methods.
- Added words contain only lowercase English letters.
- Search queries contain lowercase English letters and `.`.
- Each search query has at most two dots.
- There are at most `10^4` total calls to `addWord` and `search`.

Source: [LeetCode](https://leetcode.com/problems/design-add-and-search-words-data-structure/) · [public statement mirror](https://leetcode.doocs.org/en/lc/211/).
