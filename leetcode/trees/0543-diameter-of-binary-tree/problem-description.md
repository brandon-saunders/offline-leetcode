# 543. Diameter of Binary Tree

Easy

Return the diameter of binary tree `root`: the largest number of edges on a path between any two nodes. The maximizing path is allowed to lie entirely inside a subtree; it need not include the root.

Tree lists below use level-order notation: `null` marks a missing child, and trailing missing positions are omitted.

## Example 1

**Input:** `root = [1,2,3,4,5]`  
**Output:** `3`

**Explanation:** For example, the path 4 → 2 → 1 → 3 contains three edges.

| Node | Left child | Right child |
| --- | --- | --- |
| 1 | 2 | 3 |
| 2 | 4 | 5 |

Nodes 3, 4, and 5 are leaves.

## Example 2

**Input:** `root = [1,2]`  
**Output:** `1`

## Constraints

- The tree contains 1 to `10^4` nodes.
- `-100 <= Node.val <= 100`.

Source: [LeetCode](https://leetcode.com/problems/diameter-of-binary-tree/) · [public statement mirror](https://leetcode.doocs.org/en/lc/543/).
