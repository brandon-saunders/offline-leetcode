# 66. Plus One

Easy

`digits` stores a nonnegative decimal integer, most significant digit first, with no unnecessary leading zeroes. Add one and return the resulting digit array. The input array may be modified; an in-place result is not required.

## Example 1

**Input:** `digits = [1,2,3]`

**Output:** `[1,2,4]`

**Explanation:** `123 + 1 = 124`.

## Example 2

**Input:** `digits = [4,3,2,1]`

**Output:** `[4,3,2,2]`

**Explanation:** `4321 + 1 = 4322`.

## Example 3

**Input:** `digits = [9]`

**Output:** `[1,0]`

**Explanation:** `9 + 1 = 10` requires an extra digit.

## Constraints

- `1 <= len(digits) <= 100`.
- `0 <= digits[i] <= 9`.
- The representation has no leading zeroes, except `[0]` for zero.

Source: [LeetCode](https://leetcode.com/problems/plus-one/); [public statement mirror](https://leetcode.doocs.org/en/lc/66/). Examples and bounds checked against the pinned public statement.
