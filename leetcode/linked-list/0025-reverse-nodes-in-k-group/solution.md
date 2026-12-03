# Solution: Reverse Nodes in k-Group

## Baseline
- Attach a sentinel node before `head` and track `before`, the node immediately preceding the current group.
- Look ahead `k` steps from `before` to find `last`; if fewer than `k` nodes remain, return `sentinel.next` without modifying the tail.
- Save `after = last.next`, then reverse the `k` nodes in place by initializing `previous = after` so the group's original head links directly to the suffix.
- Reconnect `before.next = last` and advance `before` to the original first node of the group (its new tail) before repeating.

## Complexity
**Time**: O(n)
- Each complete group of `k` nodes is scanned once to verify length and once to reverse its links, doing O(k) work per group.
- Any final incomplete group of fewer than `k` nodes is scanned once and left untouched, yielding O(n) total time.

```python
while True:
    last = before
    for _ in range(k):             # O(k) lookahead per group
        last = last.next
        if last is None:
            return sentinel.next
    while current is not after:    # O(k) reversal per group
        ...
```

**Space**: O(1)
- Only a constant number of node pointers (`sentinel`, `before`, `last`, `after`, `first`, `previous`, `current`) are maintained.
- Reversal is performed iteratively in place, avoiding O(n / k) recursion stack space.

```python
sentinel = ListNode(next=head)
before = sentinel  # O(1) auxiliary pointers
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        # Collect all nodes into an array
        nodes = []
        current = head
        while current is not None:
            nodes.append(current)
            current = current.next

        # Reverse every complete k-sized slice in the array
        for i in range(0, len(nodes) - k + 1, k):
            nodes[i:i + k] = reversed(nodes[i:i + k])

        # Rewire next pointers according to the updated order
        sentinel = ListNode()
        tail = sentinel
        for node in nodes:
            tail.next = node
            tail = node
        tail.next = None

        return sentinel.next

# Time:  O(n) — single pass to collect, reverse chunks, and rewire pointers
# Space: O(n) — stores references to all n nodes in an auxiliary array
```

</details>

<details>
<summary>Optimized: Recursive Group Reversal</summary>

```python
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        # Check if at least k nodes remain
        cursor = head
        for _ in range(k):
            if cursor is None:
                return head
            cursor = cursor.next

        # Reverse the first k nodes
        previous = None
        current = head
        for _ in range(k):
            following = current.next
            current.next = previous
            previous = current
            current = following

        # Original head is now the tail of this group; connect it to the reversed remainder
        head.next = self.reverseKGroup(current, k)
        return previous

# Time:  O(n)     — each node is visited once for lookahead and once for reversal
# Space: O(n / k) — recursion stack holds one frame per reversed group
```

</details>

<details>
<summary>Optimized: Iterative In-Place Reversal</summary>

```python
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        sentinel = ListNode(next=head)
        before = sentinel

        while True:
            # Verify that a full group of k nodes exists
            last = before
            for _ in range(k):
                last = last.next
                if last is None:
                    return sentinel.next

            after = last.next
            first = before.next

            # Reverse the group; initializing previous to after connects the new tail to the suffix
            previous = after
            current = first
            while current is not after:
                following = current.next
                current.next = previous
                previous = current
                current = following

            # Link the previous group to the new group head and advance before
            before.next = last
            before = first

# Time:  O(n) — each node is visited at most twice (lookahead and reversal)
# Space: O(1) — reverses links iteratively with a constant number of pointers
```

</details>
