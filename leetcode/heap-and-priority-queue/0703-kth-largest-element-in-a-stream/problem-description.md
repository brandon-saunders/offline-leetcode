# 703. Kth Largest Element in a Stream

Easy

Implement `KthLargest` to track the `k`th largest value in an integer stream, counting equal values separately.

- `KthLargest(k, nums)` starts the stream with `nums` and fixes the rank `k`.
- `add(val)` inserts `val` and returns the `k`th largest value among all values seen so far, including this insertion.

The constructor may receive fewer than `k` values, but every call to `add` leaves at least `k` values in the stream.

### Example 1

**Input:** `operations = ["KthLargest","add","add","add","add","add"], arguments = [[3,[4,5,8,2]],[3],[5],[10],[9],[4]]`

**Output:** `[null,4,5,5,8,8]`

### Example 2

**Input:** `operations = ["KthLargest","add","add","add","add"], arguments = [[4,[7,7,7,7,8,3]],[2],[10],[9],[9]]`

**Output:** `[null,7,7,7,8]`

**Explanation:** Repeated scores occupy separate positions in the ranking.

## Constraints

- `0 <= len(nums) <= 10^4`
- `1 <= k <= len(nums) + 1`
- `-10^4 <= nums[i], val <= 10^4`
- At most `10^4` calls to `add`.

Source: [LeetCode](https://leetcode.com/problems/kth-largest-element-in-a-stream/) · [public statement mirror](https://leetcode.doocs.org/en/lc/703/).
