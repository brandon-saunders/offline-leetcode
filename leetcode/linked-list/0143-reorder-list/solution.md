# Solution: Reorder List

## Baseline
- Use `slow` and `fast` pointers to locate the middle of the list, leaving the extra middle node in the first half for odd lengths.
- Detach the second half by setting `slow.next = None` so the two halves are independent and cannot form a cycle.
- Reverse the detached second half in place using iterative pointer reversal.
- Interleave nodes alternately from the first half and the reversed second half until the second half is exhausted.

## Complexity
**Time**: O(n)
- Finding the middle traverses `n / 2` steps with `slow` and `n` steps with `fast`, taking O(n) time.
- Reversing the second half visits `n / 2` nodes in O(n) time.
- Weaving the two halves visits each node once in O(n) time, yielding O(n) total time.

```python
while fast.next is not None and fast.next.next is not None:  # Find middle: O(n)
    slow = slow.next
    fast = fast.next.next
while current is not None:                                   # Reverse 2nd half: O(n)
    ...
while second is not None:                                    # Weave halves: O(n)
    ...
```

**Space**: O(1)
- All three phases rewire existing node pointers iteratively using only a fixed number of reference variables.

```python
slow = fast = head  # O(1) auxiliary pointers
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        if head is None or head.next is None:
            return

        # Store all node references in an array for direct two-ended access
        nodes = []
        curr = head
        while curr is not None:
            nodes.append(curr)
            curr = curr.next

        # Rewire links alternating from the front and back of the array
        left, right = 0, len(nodes) - 1
        while left < right:
            nodes[left].next = nodes[right]
            left += 1
            if left == right:
                break
            nodes[right].next = nodes[left]
            right -= 1

        # Terminate the reordered list to prevent a cycle
        nodes[left].next = None

# Time:  O(n) — one pass to collect nodes and one pass to reconnect them
# Space: O(n) — stores all n node references in a list
```

</details>

<details>
<summary>Optimized: Find Middle, Reverse, and Merge</summary>

```python
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        if head is None or head.next is None:
            return

        # 1. Find the end of the first half
        slow = fast = head
        while fast.next is not None and fast.next.next is not None:
            slow = slow.next
            fast = fast.next.next

        # 2. Detach and reverse the second half
        current = slow.next
        slow.next = None
        reversed_head = None
        while current is not None:
            following = current.next
            current.next = reversed_head
            reversed_head = current
            current = following

        # 3. Interleave nodes from the first half and the reversed second half
        first, second = head, reversed_head
        while second is not None:
            next_first = first.next
            next_second = second.next
            first.next = second
            second.next = next_first
            first = next_first
            second = next_second

# Time:  O(n) — three linear passes (split, reverse, weave)
# Space: O(1) — rewires pointers in place with constant extra variables
```

</details>
