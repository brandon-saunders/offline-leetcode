# 57. Insert Interval

Medium

`intervals` contains non-overlapping closed intervals sorted by increasing start. Insert the closed interval `newInterval`, merging any intervals that share at least one point. Return the resulting intervals in increasing start order with no overlaps. You may return a new list; in-place modification is not required.

## Example 1

**Input:** `intervals = [[1,3],[6,9]], newInterval = [2,5]`
**Output:** `[[1,5],[6,9]]`

## Example 2

**Input:** `intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]`
**Output:** `[[1,2],[3,10],[12,16]]`
**Explanation:** The inserted interval connects `[3,5]`, `[6,7]`, and `[8,10]`.

## Constraints

- `0 <= len(intervals) <= 10^4`.
- Every interval, including `newInterval`, has two entries with `0 <= start <= end <= 10^5`.
- The existing intervals are non-overlapping and sorted by increasing start.

Source note: Contract and examples verified against the [LeetCode statement](https://leetcode.com/problems/insert-interval/) as reproduced by the pinned [public statement mirror](https://leetcode.doocs.org/en/lc/57/). Wording here is original.
