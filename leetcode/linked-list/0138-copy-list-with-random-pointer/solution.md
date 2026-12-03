# Solution: Copy List with Random Pointer

## Baseline
- Use a hash map `copies` keyed by original `Node` object identity so duplicate values never collide.
- In a first pass over `next`, allocate one fresh `Node(current.val)` per original node and store `copies[current] = copy`.
- In a second pass, wire each copy's `next` and `random` pointers using `copies.get(current.next)` and `copies.get(current.random)`.
- Return `copies.get(head)`, leaving the original list completely unmodified.

## Complexity
**Time**: O(n)
- The first pass allocates and maps all `n` nodes in O(1) expected time per node.
- The second pass resolves `next` and `random` via O(1) expected hash lookups, totaling O(n) time.

```python
while current is not None:                    # Pass 1: O(n) node allocation
    copies[current] = Node(current.val)
    current = current.next

while current is not None:                    # Pass 2: O(n) pointer wiring
    copies[current].next = copies.get(current.next)
    copies[current].random = copies.get(current.random)
    current = current.next
```

**Space**: O(n)
- The `copies` dictionary stores one entry per original node, using O(n) auxiliary space (excluding the O(n) output list).

```python
copies = {}  # O(n) mapping from original Node to copied Node
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def copyRandomList(self, head: Node | None) -> Node | None:
        if head is None:
            return None

        # Allocate copied nodes and store both original and copied chains in arrays
        originals = []
        cloned = []
        current = head
        while current is not None:
            originals.append(current)
            cloned.append(Node(current.val))
            current = current.next

        # Wire next and locate each random target by linear scan in originals
        n = len(originals)
        for i in range(n):
            if i + 1 < n:
                cloned[i].next = cloned[i + 1]
            if originals[i].random is not None:
                target_idx = originals.index(originals[i].random)
                cloned[i].random = cloned[target_idx]

        return cloned[0]

# Time:  O(n²) — each of the n random pointers performs an O(n) linear search
# Space: O(n)  — stores arrays of original and cloned nodes
```

</details>

<details>
<summary>Optimized: Hash Map</summary>

```python
class Solution:
    def copyRandomList(self, head: Node | None) -> Node | None:
        # Pass 1: map each original node identity to its newly allocated copy
        copies = {}
        current = head
        while current is not None:
            copies[current] = Node(current.val)
            current = current.next

        # Pass 2: wire next and random pointers using the identity map
        current = head
        while current is not None:
            copied = copies[current]
            copied.next = copies.get(current.next)
            copied.random = copies.get(current.random)
            current = current.next

        return copies.get(head)

# Time:  O(n) — two linear passes with O(1) expected hash map lookups
# Space: O(n) — hash map stores n original-to-copy node mappings (excluding output)
```

</details>

## Bonus
### Interweaving Nodes (O(1) Space)
- Avoid a hash map by temporarily inserting each copied node immediately after its original node in the list (`A -> A' -> B -> B'`).
- In a second pass, set each copy's `random` pointer to `current.random.next` (whenever `current.random` is not `None`), since every original node's copy sits directly at its `.next`.
- In a third pass, restore the original `next` links and link the copied nodes together to return the cloned list head.

**Time**: O(n) — three linear passes to interweave, assign randoms, and unweave
**Space**: O(1) — no auxiliary map; only constant pointers (excluding output nodes)

<details>
<summary>Interweaving Nodes (O(1) Space)</summary>

```python
class Solution:
    def copyRandomList(self, head: Node | None) -> Node | None:
        if head is None:
            return None

        # Pass 1: interweave each copy immediately after its original node
        current = head
        while current is not None:
            copy = Node(current.val, current.next)
            current.next = copy
            current = copy.next

        # Pass 2: assign random pointers using original.random.next
        current = head
        while current is not None:
            if current.random is not None:
                current.next.random = current.random.next
            current = current.next.next

        # Pass 3: separate the interwoven list back into original and copied lists
        copied_head = head.next
        current = head
        while current is not None:
            copy = current.next
            current.next = copy.next
            copy.next = copy.next.next if copy.next is not None else None
            current = current.next

        return copied_head

# Time:  O(n) — three linear passes to interweave, assign randoms, and unweave
# Space: O(1) — no auxiliary map; only constant pointers (excluding output nodes)
```

</details>
