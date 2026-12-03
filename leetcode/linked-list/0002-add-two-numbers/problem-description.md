# 2. Add Two Numbers

Medium

Two nonempty singly linked lists, `l1` and `l2`, encode nonnegative integers. Each node holds one decimal digit, with the least significant digit first. Return a linked list encoding their sum in the same order. Neither input has leading zeros, except for the single-node representation of zero.

For example, the chain `2 -> 4 -> 3` represents 342; the returned digits also run from units toward higher places.

Array notation below lists node values from head to tail; `[]` denotes an empty list.

## Example 1

**Input:** `l1 = [2,4,3], l2 = [5,6,4]`

**Output:** `[7,0,8]`

**Explanation:** The lists represent 342 and 465; their sum is 807, represented by `7 -> 0 -> 8`.

## Example 2

**Input:** `l1 = [0], l2 = [0]`

**Output:** `[0]`

## Example 3

**Input:** `l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9]`

**Output:** `[8,9,9,9,0,0,0,1]`

## Constraints

- Each input has between 1 and 100 nodes.
- `0 <= Node.val <= 9`.
- Each input has no leading zeros, unless it represents zero itself.

Source: [LeetCode](https://leetcode.com/problems/add-two-numbers/); statement and examples checked against the [public mirror](https://leetcode.doocs.org/en/lc/2/).
