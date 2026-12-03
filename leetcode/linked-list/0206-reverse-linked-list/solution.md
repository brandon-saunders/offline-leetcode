# Solution: Reverse Linked List

## Baseline
- Maintain `previous` (initially `None`) as the head of the reversed prefix and `current` (initially `head`) as the head of the remaining list.
- At each step, save `current.next` so the rest of the list is not lost when the link is reversed.
- Redirect `current.next` to `previous`, then advance `previous` to `current` and `current` to the saved next node.
- Stop when `current` becomes `None` and return `previous` as the new head.

## Complexity
**Time**: O(n)
- The `while` loop visits each of the `n` nodes exactly once and performs O(1) pointer updates per node.

```python
while current is not None:      # O(n) iterations
    following = current.next    # O(1) work per node
    current.next = previous
    previous = current
    current = following
```

**Space**: O(1)
- Only three pointer references (`previous`, `current`, `following`) are stored; no extra data structures or recursion stack are used.

```python
previous = None
current = head  # O(1) auxiliary pointers
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        if head is None:
            return None

        # Collect all nodes in an array
        nodes = []
        curr = head
        while curr is not None:
            nodes.append(curr)
            curr = curr.next

        # Reconnect nodes in reverse order
        for i in range(len(nodes) - 1, 0, -1):
            nodes[i].next = nodes[i - 1]
        nodes[0].next = None

        return nodes[-1]

# Time:  O(n) — one pass to collect nodes and one pass to relink them
# Space: O(n) — stores all n node references in a list
```

</details>

<details>
<summary>Optimized: Recursive</summary>

```python
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head

        # Reverse the suffix starting at head.next
        new_head = self.reverseList(head.next)
        # Point the next node back to head and clear head's forward link
        head.next.next = head
        head.next = None
        return new_head

# Time:  O(n) — visits each of the n nodes once
# Space: O(n) — recursion stack grows to depth n
```

</details>

<details>
<summary>Optimized: Iterative Pointer Reversal</summary>

```python
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        previous = None
        current = head

        # Reverse links one node at a time
        while current is not None:
            following = current.next
            current.next = previous
            previous = current
            current = following

        return previous

# Time:  O(n) — visits each node once with O(1) pointer updates
# Space: O(1) — uses only a constant number of pointers
```

</details>
