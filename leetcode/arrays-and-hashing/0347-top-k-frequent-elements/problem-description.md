# 347. Top K Frequent Elements

Medium

Return the `k` distinct values with the highest occurrence counts in `nums`. The answer is guaranteed to be unique. Output order does not matter.

### Example 1
**Input:** `nums = [1,1,1,2,2,3], k = 2`  
**Output:** `[1,2]`

### Example 2
**Input:** `nums = [1], k = 1`  
**Output:** `[1]`

### Example 3
**Input:** `nums = [1,2,1,2,1,2,3,1,3,2], k = 2`  
**Output:** `[1,2]`

## Constraints

- `1 <= len(nums) <= 10^5`
- `-10^4 <= nums[i] <= 10^4`
- `1 <= k <=` the number of distinct values in `nums`.
- The set of `k` most frequent values is unique.

## Follow-up

Use an algorithm whose time complexity is better than `O(n log n)`, where `n = len(nums)`.

---

Sources: [LeetCode](https://leetcode.com/problems/top-k-frequent-elements/); [public statement mirror](https://leetcode.doocs.org/en/lc/347/).
