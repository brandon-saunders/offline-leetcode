# 338. Counting Bits

Easy

Return a list `ans` of length `n + 1` where `ans[i]` counts the `1` bits in the binary representation of `i`, for every integer from `0` through `n`.

Do not use a built-in population-count function.

**Follow-up:** Counting each number separately readily gives `O(n log n)` time. Can you fill the list in a single pass with `O(n)` time?

### Example 1
**Input:** `n = 2`  
**Output:** `[0,1,1]`

| Integer | Binary | Number of ones |
| ---: | --- | ---: |
| 0 | `0` | 0 |
| 1 | `1` | 1 |
| 2 | `10` | 1 |

### Example 2
**Input:** `n = 5`  
**Output:** `[0,1,1,2,1,2]`

| Integer | Binary | Number of ones |
| ---: | --- | ---: |
| 0 | `0` | 0 |
| 1 | `1` | 1 |
| 2 | `10` | 1 |
| 3 | `11` | 2 |
| 4 | `100` | 1 |
| 5 | `101` | 2 |

## Constraints

- `0 <= n <= 10^5`.

Source: [LeetCode](https://leetcode.com/problems/counting-bits/) · [public statement mirror](https://leetcode.doocs.org/en/lc/338/).
