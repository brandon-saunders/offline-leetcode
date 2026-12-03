# 110. Balanced Binary Tree

Easy

Return whether the binary tree rooted at `root` is height-balanced. At **every** node, the heights of its left and right subtrees must differ by at most one. The empty tree is balanced.

Tree arrays below use level-order serialization: `null` marks an absent child, and trailing absent children are omitted. In the local shape tables, `L` and `R` are steps from the root; `—` means no child.

## Example 1

**Input:** `root = [3,9,20,null,null,15,7]`

**Output:** `true`

Shape of root:

| Node path (value) | Left child | Right child |
| --- | --- | --- |
| root (3) | L (9) | R (20) |
| L (9) | — | — |
| R (20) | RL (15) | RR (7) |
| RL (15) | — | — |
| RR (7) | — | — |

## Example 2

**Input:** `root = [1,2,2,3,3,null,null,4,4]`

**Output:** `false`

**Explanation:** At the root, the two subtree heights differ by two.

Shape of root:

| Node path (value) | Left child | Right child |
| --- | --- | --- |
| root (1) | L (2) | R (2) |
| L (2) | LL (3) | LR (3) |
| R (2) | — | — |
| LL (3) | LLL (4) | LLR (4) |
| LR (3) | — | — |
| LLL (4) | — | — |
| LLR (4) | — | — |

## Example 3

**Input:** `root = []`

**Output:** `true`

## Constraints

- The tree has 0 to 5000 nodes.
- `-10^4 <= Node.val <= 10^4`.

Source: [LeetCode statement](https://leetcode.com/problems/balanced-binary-tree/); verified against the [public statement mirror](https://leetcode.doocs.org/en/lc/110/). Wording and local shape tables are original.
