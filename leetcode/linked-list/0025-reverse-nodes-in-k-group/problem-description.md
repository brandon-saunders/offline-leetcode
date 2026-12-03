# 25. Reverse Nodes in k-Group

Hard

Reverse the nodes of the singly linked list headed by `head` in consecutive groups of size `k`, returning the new head. Leave any final group with fewer than `k` nodes in its original order. Change links, not the values stored in nodes.

**Follow-up:** Can you use `O(1)` extra memory?

Array notation below lists node values from head to tail; `[]` denotes an empty list.

## Example 1

**Input:** `head = [1,2,3,4,5], k = 2`

**Output:** `[2,1,4,3,5]`

**Explanation:** The pairs reverse; the final single node stays in place.

## Example 2

**Input:** `head = [1,2,3,4,5], k = 3`

**Output:** `[3,2,1,4,5]`

**Explanation:** The first three nodes reverse; the last two remain in order.

## Constraints

- The length `n` satisfies `1 <= k <= n <= 5000`.
- `0 <= Node.val <= 1000`.

Source: [LeetCode](https://leetcode.com/problems/reverse-nodes-in-k-group/); statement and examples checked against the [public mirror](https://leetcode.doocs.org/en/lc/25/).
