# Solution: Merge k Sorted Lists

## Baseline
- Merge the `k` lists in pairs over `log k` rounds, halving the number of remaining lists in each round.
- In each round, combine adjacent pairs `(lists[i], lists[i + step])` using a standard two-pointer merge with a sentinel node.
- Store each merged head back into `lists[i]` and double `step` after the round so no extra list array is allocated.
- Repeat until `step >= len(lists)`, leaving the single merged list at `lists[0]`.

## Complexity
**Time**: O(N log k)
- There are `⌈log₂ k⌉` merge rounds because the number of active lists halves each round.
- Every node across all lists is visited at most once per round, totaling O(N) work per round.
- Combining O(log k) rounds with O(N) work per round gives O(N log k) total time.

```python
step = 1
while step < len(lists):                       # O(log k) rounds
    for i in range(0, len(lists) - step, step * 2):
        lists[i] = merge_two(lists[i], lists[i + step])  # O(N) total across round
    step *= 2
```

**Space**: O(1)
- Pairwise merging is performed bottom-up in place on `lists`, using only a constant number of pointers and a sentinel node.
- Existing `ListNode` objects are relinked without allocating new nodes or a recursion stack.

```python
sentinel = ListNode()
tail = sentinel  # O(1) auxiliary pointers reused in each merge
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        # Collect all node values across all k lists
        values = []
        for head in lists:
            current = head
            while current is not None:
                values.append(current.val)
                current = current.next

        # Sort values and build a new linked list
        values.sort()
        sentinel = ListNode()
        tail = sentinel
        for val in values:
            tail.next = ListNode(val)
            tail = tail.next

        return sentinel.next

# Time:  O(N log N) — collecting N values takes O(N) and sorting them takes O(N log N)
# Space: O(N)       — stores all N values in an array and allocates N new nodes
```

</details>

<details>
<summary>Optimized: Min-Heap</summary>

```python
from heapq import heapify, heappop, heappush


class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        # Store (value, list_index, node) so ties break on index instead of comparing ListNodes
        frontier = [
            (head.val, index, head)
            for index, head in enumerate(lists)
            if head is not None
        ]
        heapify(frontier)

        sentinel = ListNode()
        tail = sentinel

        # Repeatedly pop the smallest frontier node and push its successor
        while frontier:
            _, index, node = heappop(frontier)
            tail.next = node
            tail = node
            if node.next is not None:
                heappush(frontier, (node.next.val, index, node.next))

        tail.next = None
        return sentinel.next

# Time:  O(N log k) — each of the N nodes is pushed and popped once in a heap of size at most k
# Space: O(k)       — heap holds at most one frontier node per input list
```

</details>

<details>
<summary>Optimized: Divide and Conquer</summary>

```python
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        if not lists:
            return None

        def merge_two(a: ListNode | None, b: ListNode | None) -> ListNode | None:
            sentinel = ListNode()
            tail = sentinel
            # Splice the smaller head onto the merged chain
            while a is not None and b is not None:
                if a.val <= b.val:
                    tail.next = a
                    a = a.next
                else:
                    tail.next = b
                    b = b.next
                tail = tail.next
            tail.next = a if a is not None else b
            return sentinel.next

        # Merge lists in pairs bottom-up, doubling the stride each round
        step = 1
        n = len(lists)
        while step < n:
            for i in range(0, n - step, step * 2):
                lists[i] = merge_two(lists[i], lists[i + step])
            step *= 2

        return lists[0]

# Time:  O(N log k) — O(log k) merge rounds, each scanning all N nodes once
# Space: O(1)       — bottom-up iterative merging reuses existing nodes with constant pointers
```

</details>
