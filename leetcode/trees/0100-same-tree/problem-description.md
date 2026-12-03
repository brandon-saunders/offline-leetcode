# 100. Same Tree

Easy

Return whether binary trees `p` and `q` are identical: they must have the same child structure and the same value at every corresponding node.

Tree arrays below use level-order serialization: `null` marks an absent child, and trailing absent children are omitted. In the local shape tables, `L` and `R` are steps from the root; `—` means no child.

## Example 1

**Input:** `p = [1,2,3], q = [1,2,3]`

**Output:** `true`

Shape of p and q:

| Node path (value) | Left child | Right child |
| --- | --- | --- |
| root (1) | L (2) | R (3) |
| L (2) | — | — |
| R (3) | — | — |

## Example 2

**Input:** `p = [1,2], q = [1,null,2]`

**Output:** `false`

**Explanation:** The child occupies a different side.

Shape of p:

| Node path (value) | Left child | Right child |
| --- | --- | --- |
| root (1) | L (2) | — |
| L (2) | — | — |

Shape of q:

| Node path (value) | Left child | Right child |
| --- | --- | --- |
| root (1) | — | R (2) |
| R (2) | — | — |

## Example 3

**Input:** `p = [1,2,1], q = [1,1,2]`

**Output:** `false`

**Explanation:** Corresponding children have different values.

Shape of p:

| Node path (value) | Left child | Right child |
| --- | --- | --- |
| root (1) | L (2) | R (1) |
| L (2) | — | — |
| R (1) | — | — |

Shape of q:

| Node path (value) | Left child | Right child |
| --- | --- | --- |
| root (1) | L (1) | R (2) |
| L (1) | — | — |
| R (2) | — | — |

## Constraints

- Each tree has 0 to 100 nodes.
- `-10^4 <= Node.val <= 10^4`.

Source: [LeetCode statement](https://leetcode.com/problems/same-tree/); verified against the [public statement mirror](https://leetcode.doocs.org/en/lc/100/). Wording and local shape tables are original.
