# 143. Reorder List

Medium

Rearrange a singly linked list in place by alternating nodes from its front and back. For original nodes `L0, L1, ..., Ln`, the required order is:

```text
L0 -> Ln -> L1 -> L(n-1) -> L2 -> L(n-2) -> ...
```

Change links between the existing nodes; do not change their values. The method returns `None`, and the original head remains the head of the reordered list.

## Example 1
**Input:** `head = [1,2,3,4]`  
**Output:** `[1,4,2,3]`

## Example 2
**Input:** `head = [1,2,3,4,5]`  
**Output:** `[1,5,2,4,3]`

In each example the displayed output describes the mutated list, not a return value.

## Constraints

- The number of nodes is in `[1, 5 * 10^4]`.
- `1 <= Node.val <= 1000`.

## Sources

Specification and examples verified against [LeetCode](https://leetcode.com/problems/reorder-list/) and its [public statement mirror](https://leetcode.doocs.org/en/lc/143/).
