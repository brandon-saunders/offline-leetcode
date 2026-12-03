# 494. Target Sum

Medium

Assign either `+` or `-` to every position of `nums`, then evaluate the resulting sum. Return how many distinct sign assignments have value `target`.

For example, `[2,1]` can produce the expression `+2-1`. Each array position receives its own sign, even when values repeat or are zero.

### Example 1

**Input:** `nums = [1,1,1,1,1], target = 3`  
**Output:** `5`  
**Explanation:** Exactly one of the five positions must receive a minus sign:

```text
-1 +1 +1 +1 +1 = 3
+1 -1 +1 +1 +1 = 3
+1 +1 -1 +1 +1 = 3
+1 +1 +1 -1 +1 = 3
+1 +1 +1 +1 -1 = 3
```

### Example 2

**Input:** `nums = [1], target = 1`  
**Output:** `1`

## Constraints

- `1 <= len(nums) <= 20`.
- `0 <= nums[i] <= 1000`.
- `0 <= sum(nums) <= 1000`.
- `-1000 <= target <= 1000`.

## Sources

Specification and examples verified against [LeetCode](https://leetcode.com/problems/target-sum/) and its [public statement mirror](https://leetcode.doocs.org/en/lc/494/).
