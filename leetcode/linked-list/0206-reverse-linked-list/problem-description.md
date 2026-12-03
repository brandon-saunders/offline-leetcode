# 206. Reverse Linked List

Easy

Given the `head` of a singly linked list, reverse the order of its nodes and return the new head. If the list is empty, return `None`.

For this offline version, reuse the original nodes rather than constructing a new list with the same values.

### Example 1

**Input:** `head = [1,2,3,4,5]`

**Output:** `[5,4,3,2,1]`

```mermaid
flowchart TB
    subgraph before["Before"]
        direction LR
        a1["1"] --> a2["2"] --> a3["3"] --> a4["4"] --> a5["5"] --> aEnd["None"]
    end
    subgraph after["After"]
        direction LR
        b5["5"] --> b4["4"] --> b3["3"] --> b2["2"] --> b1["1"] --> bEnd["None"]
    end
```

### Example 2

**Input:** `head = [1,2]`

**Output:** `[2,1]`

### Example 3

**Input:** `head = []`

**Output:** `[]`

### Constraints

- The list contains between `0` and `5,000` nodes, inclusive.
- `-5,000 <= Node.val <= 5,000`.

**Follow-up:** Can you implement both iterative and recursive versions?

<!-- Sources: https://leetcode.com/problems/reverse-linked-list/ ; https://leetcode.doocs.org/en/lc/206/ -->
