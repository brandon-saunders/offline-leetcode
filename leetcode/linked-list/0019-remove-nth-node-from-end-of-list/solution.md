# Solution: Remove Nth Node From End of List

## Baseline
- Attach a `sentinel` (dummy) node before `head` so removing the first node works identically to removing any other node.
- Place two pointers, `ahead` and `behind`, at `sentinel` and advance `ahead` by `n` steps to create an `n`-node gap.
- Move both `ahead` and `behind` forward together one step at a time until `ahead.next` is `None`.
- At that point, `behind` sits immediately before the target node, so unlink it with `behind.next = behind.next.next`.
- Return `sentinel.next`.

## Complexity
**Time**: O(L)
- Let `L` be the number of nodes in the linked list.
- `ahead` traverses the list in a single forward pass of `L` steps, doing O(1) work per step.

```python
for _ in range(n):               # n steps
    ahead = ahead.next
while ahead.next is not None:    # L - n steps
    ahead = ahead.next
    behind = behind.next
```

**Space**: O(1)
- Only three pointers (`sentinel`, `ahead`, `behind`) are allocated regardless of list length.

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        # First pass: compute total length of the list
        length = 0
        curr = head
        while curr is not None:
            length += 1
            curr = curr.next

        # Second pass: walk to the predecessor of the node to delete
        sentinel = ListNode(next=head)
        prev = sentinel
        for _ in range(length - n):
            prev = prev.next

        prev.next = prev.next.next
        return sentinel.next

# Time:  O(L) — two passes over the L nodes of the list
# Space: O(1) — only constant pointer and counter variables
```

</details>

<details>
<summary>Optimized: Two Pointers (One Pass)</summary>

```python
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        sentinel = ListNode(next=head)
        ahead = sentinel
        behind = sentinel

        # Establish an n-node gap between ahead and behind
        for _ in range(n):
            ahead = ahead.next

        # Advance both pointers until ahead reaches the tail
        while ahead.next is not None:
            ahead = ahead.next
            behind = behind.next

        # Bypass the nth node from the end
        behind.next = behind.next.next
        return sentinel.next

# Time:  O(L) — single forward pass across all L nodes
# Space: O(1) — only constant pointer variables are used
```

</details>
