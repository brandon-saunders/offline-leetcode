# 19. Remove Nth Node From End of List

Medium

Remove the node that is `n` positions from the end of the singly linked list headed by `head`, then return the resulting head. Counting from the end starts at 1, so `n = 1` removes the tail.

**Follow-up:** Can you do this in one pass?

Array notation below lists node values from head to tail; `[]` denotes an empty list.

## Example 1

**Input:** `head = [1,2,3,4,5], n = 2`

**Output:** `[1,2,3,5]`

**Explanation:** The second node from the end is the node containing 4.

## Example 2

**Input:** `head = [1], n = 1`

**Output:** `[]`

## Example 3

**Input:** `head = [1,2], n = 1`

**Output:** `[1]`

## Constraints

- The list length `sz` satisfies `1 <= sz <= 30`.
- `0 <= Node.val <= 100`.
- `1 <= n <= sz`.

Source: [LeetCode](https://leetcode.com/problems/remove-nth-node-from-end-of-list/); statement and examples checked against the [public mirror](https://leetcode.doocs.org/en/lc/19/).
