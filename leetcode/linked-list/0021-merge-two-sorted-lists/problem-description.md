# 21. Merge Two Sorted Lists

Easy

Given the heads `list1` and `list2` of two nondecreasing singly linked lists, splice their existing nodes into one nondecreasing list and return its head. Keep every node, including nodes with equal values.

Array notation below lists node values from head to tail; `[]` denotes an empty list.

## Example 1

**Input:** `list1 = [1,2,4], list2 = [1,3,4]`

**Output:** `[1,1,2,3,4,4]`

## Example 2

**Input:** `list1 = [], list2 = []`

**Output:** `[]`

## Example 3

**Input:** `list1 = [], list2 = [0]`

**Output:** `[0]`

## Constraints

- Each of the two lists has between 0 and 50 nodes.
- `-100 <= Node.val <= 100`.
- Both inputs are sorted in nondecreasing order.

Source: [LeetCode](https://leetcode.com/problems/merge-two-sorted-lists/); statement and examples checked against the [public mirror](https://leetcode.doocs.org/en/lc/21/).
