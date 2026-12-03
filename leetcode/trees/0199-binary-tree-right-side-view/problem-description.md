# 199. Binary Tree Right Side View

Medium

Imagine viewing the binary tree rooted at `root` from its right side. Return the visible node values from top to bottom: the rightmost node at each occupied depth.

Tree arrays below use level-order serialization: `null` marks an absent child, and trailing absent children are omitted. In the local shape tables, `L` and `R` are steps from the root; `—` means no child.

## Example 1

**Input:** `root = [1,2,3,null,5,null,4]`

**Output:** `[1,3,4]`

Shape of root:

| Node path (value) | Left child | Right child |
| --- | --- | --- |
| root (1) | L (2) | R (3) |
| L (2) | — | LR (5) |
| R (3) | — | RR (4) |
| LR (5) | — | — |
| RR (4) | — | — |

## Example 2

**Input:** `root = [1,2,3,4,null,null,null,5]`

**Output:** `[1,3,4,5]`

**Explanation:** The deeper nodes 4 and 5 remain visible even though they belong to the left subtree.

Shape of root:

| Node path (value) | Left child | Right child |
| --- | --- | --- |
| root (1) | L (2) | R (3) |
| L (2) | LL (4) | — |
| R (3) | — | — |
| LL (4) | LLL (5) | — |
| LLL (5) | — | — |

## Example 3

**Input:** `root = [1,null,3]`

**Output:** `[1,3]`

## Example 4

**Input:** `root = []`

**Output:** `[]`

## Constraints

- The tree has 0 to 100 nodes.
- `-100 <= Node.val <= 100`.

Source: [LeetCode statement](https://leetcode.com/problems/binary-tree-right-side-view/); verified against the [public statement mirror](https://leetcode.doocs.org/en/lc/199/). Wording and local shape tables are original.
