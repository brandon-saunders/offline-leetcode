# 295. Find Median from Data Stream

Hard

Implement `MedianFinder` for a stream of integers:

- `MedianFinder()` starts an empty stream.
- `addNum(num)` inserts one integer and returns `None`.
- `findMedian()` returns the median of all inserted values. For an odd count, use the middle value in sorted order; for an even count, average the two middle values. For example, `[2,3,4]` has median `3`, and `[2,3]` has median `2.5`.

Answers within `10^-5` of the true median are accepted.

**Follow-ups:** How could you optimize if every number is in `[0,100]`? What if only 99% of numbers are in that range?

### Example 1

**Input:** `operations = ["MedianFinder","addNum","addNum","findMedian","addNum","findMedian"], arguments = [[],[1],[2],[],[3],[]]`

**Output:** `[null,null,null,1.5,null,2.0]`

**Explanation:** Insert 1 and 2, query their average, then insert 3 and query the middle value.

## Constraints

- `-10^5 <= num <= 10^5`
- Every `findMedian()` call occurs after at least one insertion.
- At most `5 * 10^4` total calls to `addNum` and `findMedian`.

Source: [LeetCode](https://leetcode.com/problems/find-median-from-data-stream/) · [public statement mirror](https://leetcode.doocs.org/en/lc/295/).
