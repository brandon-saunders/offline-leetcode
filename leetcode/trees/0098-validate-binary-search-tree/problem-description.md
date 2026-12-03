# 98. Validate Binary Search Tree

Medium

Return whether `root` is a valid binary search tree. At every node, **all** values in its left subtree must be strictly smaller than its value, and **all** values in its right subtree must be strictly larger. Both subtrees must satisfy the same rule. Equal keys are not allowed.

Tree arrays below use level-order serialization: `null` marks an absent child, and trailing absent children are omitted. In the local shape tables, `L` and `R` are steps from the root; `—` means no child.

## Example 1

**Input:** `root = [2,1,3]`

**Output:** `true`

Shape of root:

| Node path (value) | Left child | Right child |
| --- | --- | --- |
| root (2) | L (1) | R (3) |
| L (1) | — | — |
| R (3) | — | — |

## Example 2

**Input:** `root = [5,1,4,null,null,3,6]`

**Output:** `false`

**Explanation:** The right child 4 is smaller than the root 5.

Shape of root:

| Node path (value) | Left child | Right child |
| --- | --- | --- |
| root (5) | L (1) | R (4) |
| L (1) | — | — |
| R (4) | RL (3) | RR (6) |
| RL (3) | — | — |
| RR (6) | — | — |

## Constraints

- The tree has 1 to `10^4` nodes.
- `-2^31 <= Node.val <= 2^31 - 1`.

Source: [LeetCode statement](https://leetcode.com/problems/validate-binary-search-tree/); verified against the [public statement mirror](https://leetcode.doocs.org/en/lc/98/). Wording and local shape tables are original.
