# Solution: Merge Two Sorted Lists

## Baseline
- Create a `sentinel` (dummy) head node and an `end` pointer to track the tail of the merged list.
- While both `list1` and `list2` are non-empty, compare their head values and attach the smaller node to `end.next`.
- Advance only the pointer of the list whose node was chosen, and move `end` forward to that node.
- Once one list becomes empty, link `end.next` directly to the remaining non-empty list.
- Return `sentinel.next`.

## Complexity
**Time**: O(m + n)
- Let `m` and `n` be the lengths of `list1` and `list2`.
- Each iteration advances either `list1` or `list2` by one node in O(1) time, visiting at most `m + n` nodes in total.

```python
while list1 is not None and list2 is not None:  # at most m + n steps
    if list1.val <= list2.val:
        end.next, list1 = list1, list1.next
    else:
        end.next, list2 = list2, list2.next
    end = end.next
```

**Space**: O(1)
- Existing nodes are spliced in place using only a constant number of pointers (`sentinel`, `end`).

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        # Collect all values from both lists
        values = []
        while list1 is not None:
            values.append(list1.val)
            list1 = list1.next
        while list2 is not None:
            values.append(list2.val)
            list2 = list2.next

        # Sort values and construct a new linked list
        values.sort()
        sentinel = ListNode()
        end = sentinel
        for val in values:
            end.next = ListNode(val)
            end = end.next

        return sentinel.next

# Time:  O((m + n) log(m + n)) — sorting all m + n collected values
# Space: O(m + n)              — stores all values and creates new nodes
```

</details>

<details>
<summary>Optimized: Recursive</summary>

```python
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        if list1 is None:
            return list2
        if list2 is None:
            return list1

        # Pick the smaller head and recursively merge the remainder
        if list1.val <= list2.val:
            list1.next = self.mergeTwoLists(list1.next, list2)
            return list1
        list2.next = self.mergeTwoLists(list1, list2.next)
        return list2

# Time:  O(m + n) — each recursive call consumes one node from either list
# Space: O(m + n) — recursion call stack depth up to m + n
```

</details>

<details>
<summary>Optimized: Iterative Two Pointers</summary>

```python
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        sentinel = ListNode()
        end = sentinel

        # Splice the smaller head node onto the merged tail
        while list1 is not None and list2 is not None:
            if list1.val <= list2.val:
                chosen = list1
                list1 = list1.next
            else:
                chosen = list2
                list2 = list2.next
            end.next = chosen
            end = chosen

        # Attach whichever sorted remainder is non-empty
        end.next = list1 if list1 is not None else list2
        return sentinel.next

# Time:  O(m + n) — each node is visited at most once
# Space: O(1)     — splices existing nodes in place with constant extra pointers
```

</details>
