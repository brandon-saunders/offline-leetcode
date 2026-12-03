# 572. Subtree of Another Tree

Easy

Given nonempty binary trees `root` and `subRoot`, decide whether some node of `root`, together with **all** its descendants, has exactly the same values and left/right structure as `subRoot`. The entire `root` tree can be the matching subtree. Return a boolean.

Tree lists below use level-order notation: `null` marks a missing child, and trailing missing positions are omitted.

## Example 1

**Input:** `root = [3,4,5,1,2], subRoot = [4,1,2]`  
**Output:** `true`

**Explanation:** The subtree at node 4 has precisely children 1 and 2.

## Example 2

**Input:** `root = [3,4,5,1,2,null,null,null,null,0], subRoot = [4,1,2]`  
**Output:** `false`

**Explanation:** In root, node 2 below node 4 has an extra left child 0. A match cannot omit that descendant.

| Node in candidate subtree | Children in `root` (left, right) | Children in `subRoot` (left, right) |
| --- | --- | --- |
| 4 | 1, 2 | 1, 2 |
| 1 | null, null | null, null |
| 2 | 0, null | null, null |

## Constraints

- `root` contains 1 to 2000 nodes.
- `subRoot` contains 1 to 1000 nodes.
- All node values are between `-10^4` and `10^4`, inclusive.

Source: [LeetCode](https://leetcode.com/problems/subtree-of-another-tree/) · [public statement mirror](https://leetcode.doocs.org/en/lc/572/).
