# 239. Sliding Window Maximum

Difficulty: Hard

A window containing `k` consecutive entries moves from the beginning of `nums` to the end, shifting right by one position each time. Return the maximum entry in every window, in window order.

## Example 1

**Input:** `nums = [1, 3, -1, -3, 5, 3, 6, 7], k = 3`

**Output:** `[3, 3, 5, 5, 6, 7]`

**Explanation:** The windows and maxima are:

| Window | Maximum |
| --- | ---: |
| `[1,3,-1]` | 3 |
| `[3,-1,-3]` | 3 |
| `[-1,-3,5]` | 5 |
| `[-3,5,3]` | 5 |
| `[5,3,6]` | 6 |
| `[3,6,7]` | 7 |

## Example 2

**Input:** `nums = [1], k = 1`

**Output:** `[1]`

**Explanation:** There is one window.

## Constraints

- `1 <= len(nums) <= 10^5`.
- `-10^4 <= nums[i] <= 10^4`.
- `1 <= k <= len(nums)`.

Source: [LeetCode](https://leetcode.com/problems/sliding-window-maximum/) · [public statement mirror](https://leetcode.doocs.org/en/lc/239/). Examples and constraints verified against the pinned public statement.
