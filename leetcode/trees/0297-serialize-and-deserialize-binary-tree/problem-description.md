# 297. Serialize and Deserialize Binary Tree

Hard

Implement `Codec` with these methods:

- `serialize(root)` returns a string encoding the binary tree.
- `deserialize(data)` reconstructs a tree with the same values and left/right structure from a string produced by `serialize`.

You choose the string format; it does not have to match the level-order notation used in these examples. The examples show the tree before and after a serialize/deserialize round trip. The encoding must contain enough information to reconstruct the tree without retaining the original node objects.

Tree lists below use level-order notation: `null` marks a missing child, and trailing missing positions are omitted.

## Example 1

**Input:** `root = [1,2,3,null,null,4,5]`  
**Output:** `[1,2,3,null,null,4,5]`

**Explanation:** The reconstructed tree has these same links:

| Node | Left child | Right child |
| --- | --- | --- |
| 1 | 2 | 3 |
| 2 | null | null |
| 3 | 4 | 5 |
| 4 | null | null |
| 5 | null | null |

## Example 2

**Input:** `root = []`  
**Output:** `[]`

## Constraints

- The tree contains 0 to `10^4` nodes.
- `-1000 <= Node.val <= 1000`.

Source: [LeetCode](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) · [public statement mirror](https://leetcode.doocs.org/en/lc/297/).
