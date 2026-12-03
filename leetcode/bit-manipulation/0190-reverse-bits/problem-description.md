# 190. Reverse Bits

Easy

Reverse the order of all 32 bits of the integer `n` and return the resulting integer. Include leading zeroes when considering the 32-bit representation.

**Follow-up:** How could you optimize the function if it is called many times?

### Example 1
**Input:** `n = 43261596`  
**Output:** `964176192`

| Integer | 32-bit representation |
| ---: | --- |
| 43261596 | `00000010100101000001111010011100` |
| 964176192 | `00111001011110000010100101000000` |

### Example 2
**Input:** `n = 2147483644`  
**Output:** `1073741822`

| Integer | 32-bit representation |
| ---: | --- |
| 2147483644 | `01111111111111111111111111111100` |
| 1073741822 | `00111111111111111111111111111110` |

## Constraints

- `0 <= n <= 2^31 - 2`.
- `n` is even.

The pinned statement uses these nonnegative, even signed-input bounds, rather than the older unsigned-input variant.

Source: [LeetCode](https://leetcode.com/problems/reverse-bits/) · [public statement mirror](https://leetcode.doocs.org/en/lc/190/).
