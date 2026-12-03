# 141. Linked List Cycle

Easy

Given the head of a singly linked list, return `True` if the list contains a cycle, and `False` otherwise.

A cycle exists when repeatedly following `next` can reach the same node again. Example notation `pos` gives the zero-based index that the last node links back to; `pos = -1` means its `next` is `None`. You receive only `head`, not `pos`.

## Example 1
**Input:** `head = [3,2,0,-4], pos = 1`  
**Output:** `true`

The structure is `3 -> 2 -> 0 -> -4`, with `-4.next` pointing back to the node holding 2 at index 1.

## Example 2
**Input:** `head = [1,2], pos = 0`  
**Output:** `true`

The structure is `1 -> 2 -> 1 -> ...`; the last node links to the original head.

## Example 3
**Input:** `head = [1], pos = -1`  
**Output:** `false`

The only node points to `None`, so there is no cycle.

## Constraints

- The list has between `0` and `10^4` nodes.
- `-10^5 <= Node.val <= 10^5`.
- `pos` is `-1` or a valid node index.

**Follow-up:** Can you use `O(1)` auxiliary memory?

## Sources

Specification and examples verified against [LeetCode](https://leetcode.com/problems/linked-list-cycle/) and its [public statement mirror](https://leetcode.doocs.org/en/lc/141/).
