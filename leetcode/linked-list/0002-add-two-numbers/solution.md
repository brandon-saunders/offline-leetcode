# Solution: Add Two Numbers

## Baseline
- Because digits are stored in reverse order, iterate through `l1` and `l2` simultaneously from the least significant digit to the most significant.
- Use a `sentinel` (dummy) head node and a `tail` pointer to build the result list cleanly without special-casing the first node.
- While either list still has nodes or `carry` is non-zero, sum the available node values plus `carry`.
- Append a new node with `total % 10`, update `carry = total // 10`, and advance any non-null input pointers.
- Return `sentinel.next` once both lists and any remaining carry have been processed.

## Complexity
**Time**: O(max(m, n))
- Let `m` and `n` be the lengths of `l1` and `l2`.
- The loop runs at most `max(m, n) + 1` times (the extra iteration handles a final carry), doing O(1) work per step.

```python
while l1 is not None or l2 is not None or carry:  # at most max(m, n) + 1 steps
    total = carry + (l1.val if l1 else 0) + (l2.val if l2 else 0)
    carry, digit = divmod(total, 10)
```

**Space**: O(1)
- Only a fixed number of pointers (`sentinel`, `end`) and integer scalars (`carry`, `total`) are used as auxiliary space (excluding the O(max(m, n)) output list).

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        # Convert each reverse-order linked list into a Python integer
        def to_int(node: ListNode | None) -> int:
            num, place = 0, 1
            while node is not None:
                num += node.val * place
                place *= 10
                node = node.next
            return num

        total = to_int(l1) + to_int(l2)
        if total == 0:
            return ListNode(0)

        # Rebuild the sum as a reverse-order linked list
        sentinel = ListNode()
        end = sentinel
        while total > 0:
            end.next = ListNode(total % 10)
            end = end.next
            total //= 10

        return sentinel.next

# Time:  O(max(m, n)) — converts both lists to integers and reconstructs the result (relies on big ints)
# Space: O(max(m, n)) — big-integer representation proportional to the number of digits (excluding output)
```

</details>

<details>
<summary>Optimized: Digit-by-Digit Addition</summary>

```python
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        sentinel = ListNode()
        end = sentinel
        carry = 0

        # Process columns until both lists and any trailing carry are exhausted
        while l1 is not None or l2 is not None or carry:
            total = carry
            if l1 is not None:
                total += l1.val
                l1 = l1.next
            if l2 is not None:
                total += l2.val
                l2 = l2.next

            carry = total // 10
            end.next = ListNode(total % 10)
            end = end.next

        return sentinel.next

# Time:  O(max(m, n)) — visits each node once with at most one extra carry step
# Space: O(1)         — constant auxiliary space (excluding the returned linked list)
```

</details>
