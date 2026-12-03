# 1448. Count Good Nodes in Binary Tree

Medium

A node is **good** if no value on the path from the root to that node is greater than the node’s own value. Count all good nodes in the given binary tree. Equality is allowed, and the root is always good.

Tree lists below use level-order notation: `null` marks a missing child, and trailing missing positions are omitted.

## Example 1

**Input:** `root = [3,1,4,3,null,1,5]`  
**Output:** `4`

**Explanation:** The good nodes are the root 3, the other 3 on path 3 → 1 → 3, node 4, and node 5.

| Root-to-node path | Is the final node good? |
| --- | --- |
| 3 | yes |
| 3 → 1 | no |
| 3 → 1 → 3 | yes |
| 3 → 4 | yes |
| 3 → 4 → 1 | no |
| 3 → 4 → 5 | yes |

## Example 2

**Input:** `root = [3,3,null,4,2]`  
**Output:** `3`

**Explanation:** The root, its child 3, and node 4 are good; node 2 has larger ancestors.

## Example 3

**Input:** `root = [1]`  
**Output:** `1`

**Explanation:** The root is good.

## Constraints

- The tree contains 1 to `10^5` nodes.
- `-10^4 <= Node.val <= 10^4`.

Source: [LeetCode](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) · [public statement mirror](https://leetcode.doocs.org/en/lc/1448/).
