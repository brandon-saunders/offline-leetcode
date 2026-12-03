# 230. Kth Smallest Element in a BST

Medium

Given a binary search tree `root` and a valid one-based rank `k`, return the value at that rank when all node values are ordered from smallest to largest.

**Follow-up:** If insertions and deletions are frequent and so are rank queries, how could the data structure support those queries more efficiently?

Tree lists below use level-order notation: `null` marks a missing child, and trailing missing positions are omitted.

## Example 1

**Input:** `root = [3,1,4,null,2], k = 1`  
**Output:** `1`

The input tree has these links (node 2 and node 4 are leaves):

| Node | Left child | Right child |
| --- | --- | --- |
| 3 | 1 | 4 |
| 1 | null | 2 |

## Example 2

**Input:** `root = [5,3,6,2,4,null,null,1], k = 3`  
**Output:** `3`

| Node | Left child | Right child |
| --- | --- | --- |
| 5 | 3 | 6 |
| 3 | 2 | 4 |
| 2 | 1 | null |

Nodes 1, 4, and 6 are leaves.

## Constraints

- The tree has `n` nodes, with `1 <= k <= n <= 10^4`.
- `0 <= Node.val <= 10^4`.
- `root` is a binary search tree.

Source: [LeetCode](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) · [public statement mirror](https://leetcode.doocs.org/en/lc/230/).
