# 1899. Merge Triplets to Form Target Triplet

Medium

You have an array `triplets` of three-integer arrays and a desired three-integer array `target`.

An operation chooses distinct indices `i` and `j` and replaces `triplets[j]` with the coordinate-wise maximum of `triplets[i]` and `triplets[j]`. For example, merging `[2,5,3]` into `[1,7,5]` updates the latter to `[2,7,5]`. The triplet at `i` is unchanged.

Return whether, after any number of operations (including zero), some element of `triplets` can equal `target`.

### Example 1

**Input:** `triplets = [[2,5,3],[1,8,4],[1,7,5]], target = [2,7,5]`

**Output:** `true`

**Explanation:** Merge the first triplet into the last one to obtain `[2,7,5]`.

### Example 2

**Input:** `triplets = [[3,4,5],[4,5,6]], target = [3,2,5]`

**Output:** `false`

**Explanation:** No merge can produce a second coordinate of 2.

### Example 3

**Input:** `triplets = [[2,5,3],[2,3,4],[1,2,5],[5,2,3]], target = [5,5,5]`

**Output:** `true`

**Explanation:** Merge the first triplet into the third to get `[2,5,5]`, then merge that into the fourth to obtain `[5,5,5]`.

## Constraints

- `1 <= triplets.length <= 10^5`
- `triplets[i].length == target.length == 3`
- All triplet and target coordinates are between `1` and `1000`, inclusive.

Source: [LeetCode statement](https://leetcode.com/problems/merge-triplets-to-form-target-triplet/); verified against the [pinned public mirror](https://leetcode.doocs.org/en/lc/1899/).
