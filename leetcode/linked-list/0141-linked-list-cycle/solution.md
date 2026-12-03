# Solution: Linked List Cycle

## Baseline
- Initialize two pointers, `slow` and `fast`, at `head`.
- While `fast` and `fast.next` are non-null, advance `slow` by 1 step and `fast` by 2 steps.
- If `slow is fast` after moving, the fast pointer has lapped the slow pointer inside a cycle, so return `True`.
- If `fast` reaches `None`, the list terminates without a cycle, so return `False`.

## Complexity
**Time**: O(n)
- In an acyclic list, `fast` reaches the end in at most `n / 2` iterations.
- In a cyclic list, once `slow` enters the cycle, the gap between `fast` and `slow` shrinks by 1 each step, so they meet within one cycle traversal for O(n) total steps.

```python
while fast is not None and fast.next is not None:  # O(n) steps
    slow = slow.next
    fast = fast.next.next
    if slow is fast:
        return True
```

**Space**: O(1)
- Only two node pointers (`slow` and `fast`) are maintained regardless of list length.

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def hasCycle(self, head: ListNode | None) -> bool:
        # Track visited node identities in a hash set
        visited = set()
        current = head

        while current is not None:
            if current in visited:
                return True
            visited.add(current)
            current = current.next

        return False

# Time:  O(n) — visits each reachable node at most once with O(1) expected set lookups
# Space: O(n) — hash set stores up to n visited node references
```

</details>

<details>
<summary>Optimized: Floyd's Fast and Slow Pointers</summary>

```python
class Solution:
    def hasCycle(self, head: ListNode | None) -> bool:
        slow = fast = head

        # Advance slow by 1 and fast by 2; check identity after moving
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True

        return False

# Time:  O(n) — fast reaches the end or laps slow within O(n) iterations
# Space: O(1) — uses only two pointers with no extra storage
```

</details>
