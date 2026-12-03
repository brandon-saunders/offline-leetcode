# 435. Non-overlapping Intervals

Medium

Return the smallest number of intervals to delete so that no remaining pair overlaps. For this problem, sharing only an endpoint is allowed: `[1,2]` and `[2,3]` do not overlap.

## Example 1

**Input:** `intervals = [[1,2],[2,3],[3,4],[1,3]]`
**Output:** `1`
**Explanation:** Delete `[1,3]`.

## Example 2

**Input:** `intervals = [[1,2],[1,2],[1,2]]`
**Output:** `2`
**Explanation:** Only one copy can remain.

## Example 3

**Input:** `intervals = [[1,2],[2,3]]`
**Output:** `0`

## Constraints

- `1 <= len(intervals) <= 10^5`.
- Each interval contains two endpoints.
- `-5 * 10^4 <= start < end <= 5 * 10^4`.

Source note: Contract and examples verified against the [LeetCode statement](https://leetcode.com/problems/non-overlapping-intervals/) as reproduced by the pinned [public statement mirror](https://leetcode.doocs.org/en/lc/435/). Wording here is original.
