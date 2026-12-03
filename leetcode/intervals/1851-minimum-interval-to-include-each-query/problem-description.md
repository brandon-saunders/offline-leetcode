# 1851. Minimum Interval to Include Each Query

Hard

Each `[left,right]` in `intervals` includes both endpoints and has size `right-left+1`. For each value in `queries`, find the size of the smallest input interval containing that value. Use `-1` if none contains it.

Return answers in the original order of `queries`. Different queries are independent and may use the same interval.

## Example 1

**Input:** `intervals = [[1,4],[2,4],[3,6],[4,4]], queries = [2,3,4,5]`
**Output:** `[3,3,1,4]`
**Explanation:** Suitable smallest intervals are `[2,4]`, `[2,4]`, `[4,4]`, and `[3,6]`, respectively.

## Example 2

**Input:** `intervals = [[2,3],[2,5],[1,8],[20,25]], queries = [2,19,5,22]`
**Output:** `[2,-1,4,6]`
**Explanation:** The smallest intervals for 2, 5, and 22 are `[2,3]`, `[2,5]`, and `[20,25]`; no interval contains 19.

## Constraints

- `1 <= len(intervals), len(queries) <= 10^5`.
- Each interval has two entries.
- `1 <= left <= right <= 10^7`.
- `1 <= queries[j] <= 10^7`.

Source note: Contract and examples verified against the [LeetCode statement](https://leetcode.com/problems/minimum-interval-to-include-each-query/) as reproduced by the pinned [public statement mirror](https://leetcode.doocs.org/en/lc/1851/). Wording here is original.
