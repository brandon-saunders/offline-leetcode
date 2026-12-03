# 202. Happy Number

Easy

Starting from the positive integer `n`, repeatedly replace the number by the sum of the squares of its decimal digits. A number is happy if this process reaches `1`. If it enters a cycle that never reaches `1`, it is not happy. Return a boolean indicating whether `n` is happy.

## Example 1

**Input:** `n = 19`

**Output:** `true`

**Explanation:** `19 -> 82 -> 68 -> 100 -> 1`, since the successive digit-square sums are `1²+9²`, `8²+2²`, `6²+8²`, and `1²+0²+0²`.

## Example 2

**Input:** `n = 2`

**Output:** `false`

**Explanation:** The sequence cycles without reaching one.

## Constraints

- `1 <= n <= 2**31 - 1`.

Source: [LeetCode](https://leetcode.com/problems/happy-number/); [public statement mirror](https://leetcode.doocs.org/en/lc/202/). Examples and bounds checked against the pinned public statement.
