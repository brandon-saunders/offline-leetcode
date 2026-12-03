# 23. Merge k Sorted Lists

Hard

The array `lists` contains the heads of `k` singly linked lists, each sorted in ascending (nondecreasing) order. Combine their values into one sorted linked list and return its head. An empty input list is represented by `None`. Include every occurrence of a repeated value.

Array notation below lists node values from head to tail; `[]` denotes an empty list.

## Example 1

**Input:** `lists = [[1,4,5],[1,3,4],[2,6]]`

**Output:** `[1,1,2,3,4,4,5,6]`

**Explanation:** The input chains are `1 -> 4 -> 5`, `1 -> 3 -> 4`, and `2 -> 6`. The result contains all eight nodes’ values in sorted order.

## Example 2

**Input:** `lists = []`

**Output:** `[]`

## Example 3

**Input:** `lists = [[]]`

**Output:** `[]`

## Constraints

- `k == len(lists)` and `0 <= k <= 10^4`.
- Each input list has between 0 and 500 nodes.
- `-10^4 <= Node.val <= 10^4`.
- Every input list is sorted in nondecreasing order.
- There are at most `10^4` nodes across all lists.

Source: [LeetCode](https://leetcode.com/problems/merge-k-sorted-lists/); statement and examples checked against the [public mirror](https://leetcode.doocs.org/en/lc/23/).
