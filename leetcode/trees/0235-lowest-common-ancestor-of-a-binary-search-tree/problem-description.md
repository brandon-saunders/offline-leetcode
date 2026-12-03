# 235. Lowest Common Ancestor of a Binary Search Tree

Medium

Return the lowest common ancestor of the given nodes `p` and `q` in binary search tree `root`. The answer is the deepest node whose subtree contains both nodes. A node counts as its own descendant. Return the existing node object, not its value or a newly constructed node. Example inputs identify `p` and `q` by their unique values.

Tree lists below use level-order notation: `null` marks a missing child, and trailing missing positions are omitted.

## Example 1

**Input:** `root = [6,2,8,0,4,7,9,null,null,3,5], p = 2, q = 8`  
**Output:** `6`

**Explanation:** The targets are in different child subtrees of node 6.

The first two examples share this tree; all unlisted nodes are leaves:

| Node | Left child | Right child |
| --- | --- | --- |
| 6 | 2 | 8 |
| 2 | 0 | 4 |
| 8 | 7 | 9 |
| 4 | 3 | 5 |

## Example 2

**Input:** `root = [6,2,8,0,4,7,9,null,null,3,5], p = 2, q = 4`  
**Output:** `2`

**Explanation:** Node 2 is itself one target and is an ancestor of node 4.

## Example 3

**Input:** `root = [2,1], p = 2, q = 1`  
**Output:** `2`

## Constraints

- There are 2 to `10^5` nodes.
- `-10^9 <= Node.val <= 10^9`; all values are unique.
- `p` and `q` are distinct existing nodes in the BST.

Source: [LeetCode](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) · [public statement mirror](https://leetcode.doocs.org/en/lc/235/).
