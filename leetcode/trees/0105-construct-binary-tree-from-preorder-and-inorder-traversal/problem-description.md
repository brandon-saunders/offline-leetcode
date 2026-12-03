# 105. Construct Binary Tree from Preorder and Inorder Traversal

Medium

The arrays `preorder` and `inorder` describe traversals of the same binary tree, whose node values are unique. Construct that tree and return its root.

Preorder visits a node, its left subtree, then its right subtree. Inorder visits the left subtree, the node, then the right subtree.

Tree arrays below use level-order serialization: `null` marks an absent child, and trailing absent children are omitted. In the local shape tables, `L` and `R` are steps from the root; `—` means no child.

## Example 1

**Input:** `preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]`

**Output:** `[3,9,20,null,null,15,7]`

Shape of output:

| Node path (value) | Left child | Right child |
| --- | --- | --- |
| root (3) | L (9) | R (20) |
| L (9) | — | — |
| R (20) | RL (15) | RR (7) |
| RL (15) | — | — |
| RR (7) | — | — |

## Example 2

**Input:** `preorder = [-1], inorder = [-1]`

**Output:** `[-1]`

## Constraints

- `1 <= len(preorder) <= 3000`.
- `len(inorder) == len(preorder)`.
- `-3000 <= preorder[i], inorder[i] <= 3000`.
- Both arrays contain unique values and have the same set of values.
- Both arrays are guaranteed to be the stated traversals of the same tree.

Source: [LeetCode statement](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/); verified against the [public statement mirror](https://leetcode.doocs.org/en/lc/105/). Wording and local shape tables are original.
