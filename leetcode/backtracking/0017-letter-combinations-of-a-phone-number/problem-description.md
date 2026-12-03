# 17. Letter Combinations of a Phone Number

Medium

For each digit in `digits`, choose one letter from its telephone key. Return every resulting string, keeping the digit positions in their original order. Answers may be returned in any order.

| Digit | Letters |
| --- | --- |
| 2 | abc |
| 3 | def |
| 4 | ghi |
| 5 | jkl |
| 6 | mno |
| 7 | pqrs |
| 8 | tuv |
| 9 | wxyz |

The digit 1 has no letters and does not occur in the input.

### Example 1
**Input:** `digits = "23"`  
**Output:** `["ad","ae","af","bd","be","bf","cd","ce","cf"]`

### Example 2
**Input:** `digits = "2"`  
**Output:** `["a","b","c"]`

## Constraints

- `1 <= len(digits) <= 4`.
- Each character is a digit from `2` through `9`.

## Source

Statement and examples verified against [LeetCode](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) via the [public statement mirror](https://leetcode.doocs.org/en/lc/17/).
