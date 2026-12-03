# 104. Maximum Depth of Binary Tree

Easy

Return the maximum depth of the binary tree rooted at `root`: the number of **nodes**, not edges, on a longest root-to-leaf path. An empty tree has depth zero.

Tree arrays below use level-order serialization: `null` marks an absent child, and trailing absent children are omitted. In the local shape tables, `L` and `R` are steps from the root; `—` means no child.

## Example 1

**Input:** `root = [3,9,20,null,null,15,7]`

**Output:** `3`

**Explanation:** A longest path is 3 → 20 → 15, containing three nodes.

Shape of root:

| Node path (value) | Left child | Right child |
| --- | --- | --- |
| root (3) | L (9) | R (20) |
| L (9) | — | — |
| R (20) | RL (15) | RR (7) |
| RL (15) | — | — |
| RR (7) | — | — |

## Example 2

**Input:** `root = [1,null,2]`

**Output:** `2`

Shape of root:

| Node path (value) | Left child | Right child |
| --- | --- | --- |
| root (1) | — | R (2) |
| R (2) | — | — |

## Constraints

- The tree has 0 to `10^4` nodes.
- `-100 <= Node.val <= 100`.

Source: [LeetCode statement](https://leetcode.com/problems/maximum-depth-of-binary-tree/); verified against the [public statement mirror](https://leetcode.doocs.org/en/lc/104/). Wording and local shape tables are original.
