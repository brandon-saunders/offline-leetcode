# 124. Binary Tree Maximum Path Sum

Hard

Return the largest sum of values along any **non-empty path** in the binary tree rooted at `root`.

A path follows edges between consecutive nodes and cannot use a node more than once. It may start and finish anywhere in the tree; it need not include the root or end at a leaf.

Tree arrays below use level-order serialization: `null` marks an absent child, and trailing absent children are omitted. In the local shape tables, `L` and `R` are steps from the root; `—` means no child.

## Example 1

**Input:** `root = [1,2,3]`

**Output:** `6`

**Explanation:** The path 2 → 1 → 3 sums to 6.

Shape of root:

| Node path (value) | Left child | Right child |
| --- | --- | --- |
| root (1) | L (2) | R (3) |
| L (2) | — | — |
| R (3) | — | — |

## Example 2

**Input:** `root = [-10,9,20,null,null,15,7]`

**Output:** `42`

**Explanation:** The path 15 → 20 → 7 sums to 42 without visiting the root.

Shape of root:

| Node path (value) | Left child | Right child |
| --- | --- | --- |
| root (-10) | L (9) | R (20) |
| L (9) | — | — |
| R (20) | RL (15) | RR (7) |
| RL (15) | — | — |
| RR (7) | — | — |

## Constraints

- The tree has 1 to `3 * 10^4` nodes.
- `-1000 <= Node.val <= 1000`.

Source: [LeetCode statement](https://leetcode.com/problems/binary-tree-maximum-path-sum/); verified against the [public statement mirror](https://leetcode.doocs.org/en/lc/124/). Wording and local shape tables are original.
