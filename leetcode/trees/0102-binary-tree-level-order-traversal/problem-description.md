# 102. Binary Tree Level Order Traversal

Medium

Return the values in the binary tree rooted at `root`, grouped by depth. List levels from the root downward, and list nodes within each level from left to right.

Tree arrays below use level-order serialization: `null` marks an absent child, and trailing absent children are omitted. In the local shape tables, `L` and `R` are steps from the root; `—` means no child.

## Example 1

**Input:** `root = [3,9,20,null,null,15,7]`

**Output:** `[[3],[9,20],[15,7]]`

Shape of root:

| Node path (value) | Left child | Right child |
| --- | --- | --- |
| root (3) | L (9) | R (20) |
| L (9) | — | — |
| R (20) | RL (15) | RR (7) |
| RL (15) | — | — |
| RR (7) | — | — |

## Example 2

**Input:** `root = [1]`

**Output:** `[[1]]`

## Example 3

**Input:** `root = []`

**Output:** `[]`

## Constraints

- The tree has 0 to 2000 nodes.
- `-1000 <= Node.val <= 1000`.

Source: [LeetCode statement](https://leetcode.com/problems/binary-tree-level-order-traversal/); verified against the [public statement mirror](https://leetcode.doocs.org/en/lc/102/). Wording and local shape tables are original.
