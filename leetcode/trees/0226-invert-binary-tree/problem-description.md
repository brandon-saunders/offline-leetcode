# 226. Invert Binary Tree

Easy

Return the root of the binary tree after reflecting it: at every node, the left and right subtrees exchange places.

Tree lists below use level-order notation: `null` marks a missing child, and trailing missing positions are omitted.

## Example 1

**Input:** `root = [4,2,7,1,3,6,9]`  
**Output:** `[4,7,2,9,6,3,1]`

**Explanation:** The children of 4 become 7 and 2; beneath them, 7 has children 9 and 6, and 2 has children 3 and 1.

| Node | Input children (left, right) | Output children (left, right) |
| --- | --- | --- |
| 4 | 2, 7 | 7, 2 |
| 2 | 1, 3 | 3, 1 |
| 7 | 6, 9 | 9, 6 |

Nodes 1, 3, 6, and 9 are leaves.

## Example 2

**Input:** `root = [2,1,3]`  
**Output:** `[2,3,1]`

## Example 3

**Input:** `root = []`  
**Output:** `[]`

## Constraints

- The tree contains 0 to 100 nodes.
- `-100 <= Node.val <= 100`.

Source: [LeetCode](https://leetcode.com/problems/invert-binary-tree/) · [public statement mirror](https://leetcode.doocs.org/en/lc/226/).
