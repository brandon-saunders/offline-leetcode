# 56. Merge Intervals

Medium

Each pair in `intervals` describes a closed interval `[start, end]`. Return non-overlapping intervals whose union is exactly the input's union, merging intervals that overlap. Sharing an endpoint counts as overlap. The output intervals may be returned in any order.

## Example 1

**Input:** `intervals = [[1,3],[2,6],[8,10],[15,18]]`
**Output:** `[[1,6],[8,10],[15,18]]`
**Explanation:** The first two intervals combine into `[1,6]`.

## Example 2

**Input:** `intervals = [[1,4],[4,5]]`
**Output:** `[[1,5]]`
**Explanation:** Both intervals include 4.

## Example 3

**Input:** `intervals = [[4,7],[1,4]]`
**Output:** `[[1,7]]`
**Explanation:** The intervals share 4, regardless of input order.

## Constraints

- `1 <= len(intervals) <= 10^4`.
- Each interval has two entries.
- `0 <= start <= end <= 10^4`.

Source note: Contract and examples verified against the [LeetCode statement](https://leetcode.com/problems/merge-intervals/) as reproduced by the pinned [public statement mirror](https://leetcode.doocs.org/en/lc/56/). Wording here is original.
