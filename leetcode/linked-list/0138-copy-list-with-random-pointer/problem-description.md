# 138. Copy List with Random Pointer

Medium

Given the head of a linked list, make a deep copy and return the copied head. Each node has `val`, `next`, and `random`; `random` may reference any node in this list, including itself, or be `None`.

The copy must contain exactly one new node for each original node, with the same value and corresponding `next` and `random` relationships. No link in the copied list may reference an original node.

Examples serialize the list in `next` order as `[value, random_index]` pairs. Indices are zero-based; `null` means no random target. You receive a node reference, not this serialization. For example, `[13,0]` means a node with value 13 whose random link targets the first node.

## Example 1
**Input:** `head = [[7,null],[13,0],[11,4],[10,2],[1,0]]`  
**Output:** `[[7,null],[13,0],[11,4],[10,2],[1,0]]`

The copied nodes form `7 -> 13 -> 11 -> 10 -> 1`. Their random targets are respectively `None`, index 0, index 4, index 2, and index 0, all within the copy.

## Example 2
**Input:** `head = [[1,1],[2,1]]`  
**Output:** `[[1,1],[2,1]]`

Both random links target the second copied node, whose random link therefore points to itself.

## Example 3
**Input:** `head = [[3,null],[3,0],[3,null]]`  
**Output:** `[[3,null],[3,0],[3,null]]`

Equal values still represent three distinct nodes.

## Constraints

- `0 <= n <= 1000`, where `n` is the number of nodes.
- `-10^4 <= Node.val <= 10^4`.
- Every random link is `None` or references a node in this list.

## Sources

Specification and examples verified against [LeetCode](https://leetcode.com/problems/copy-list-with-random-pointer/) and its [public statement mirror](https://leetcode.doocs.org/en/lc/138/).
